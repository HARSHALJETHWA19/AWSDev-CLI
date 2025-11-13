import boto3
import json
import zipfile
import os
import time

from .utils import safe_execute

class LambdaManager:
    
    def __init__(self, region="us-east-1"):
        self.lambda_client = boto3.client("lambda", region_name=region)
        self.iam = boto3.client("iam")

    def _zip_code(self, file_path, zip_name="lambda.zip"):
        with zipfile.ZipFile(zip_name, "w") as z:
            z.write(file_path, os.path.basename(file_path))
        return zip_name

    def _ensure_role(self):
        role_name = "LambdaBasicExecutionRole"

        try:
            role = self.iam.get_role(RoleName=role_name)
            return role["Role"]["Arn"]
        except self.iam.exceptions.NoSuchEntityException:
            print("[INFO] Creating IAM role for Lambda...")
            assume_policy = {
                "Version": "2012-10-17",
                "Statement": [{
                    "Effect": "Allow",
                    "Principal": {"Service": "lambda.amazonaws.com"},
                    "Action": "sts:AssumeRole"
                }]
            }

            role = self.iam.create_role(
                RoleName=role_name,
                AssumeRolePolicyDocument=json.dumps(assume_policy)
            )

            self.iam.attach_role_policy(
                RoleName=role_name,
                PolicyArn="arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
            )

            print("[INFO] Waiting for IAM role propagation...")
            time.sleep(8)
            return role["Role"]["Arn"]

    @safe_execute
    def create(self, name, file_path, runtime="python3.9", handler="lambda_handler.lambda_handler"):
        print("[INFO] Packaging Lambda...")
        zip_file = self._zip_code(file_path)

        role_arn = self._ensure_role()

        with open(zip_file, "rb") as f:
            code_data = f.read()

        resp = self.lambda_client.create_function(
            FunctionName=name,
            Runtime=runtime,
            Role=role_arn,
            Handler=handler,
            Code={"ZipFile": code_data},
            Timeout=15,
            MemorySize=128
        )

        print(f"[SUCCESS] Lambda created: {name}")
        return resp["FunctionArn"]

    @safe_execute
    def list(self):
        res = self.lambda_client.list_functions()
        return [
            {
                "name": f["FunctionName"],
                "runtime": f["Runtime"],
                "arn": f["FunctionArn"]
            }
            for f in res.get("Functions", [])
        ]

    @safe_execute
    def delete(self, name):
        self.lambda_client.delete_function(FunctionName=name)
        print(f"[SUCCESS] Lambda deleted: {name}")
