import boto3
from .utils import safe_execute

class S3Manager:
    
    def __init__(self, region="us-east-1"):
        self.client = boto3.client("s3", region_name=region)

    @safe_execute
    def create(self, bucket_name):
        print(f"[INFO] Creating bucket: {bucket_name}")
        self.client.create_bucket(Bucket=bucket_name)
        print("[SUCCESS] Bucket created.")

    @safe_execute
    def list(self):
        resp = self.client.list_buckets()
        return [b["Name"] for b in resp["Buckets"]]

    @safe_execute
    def delete(self, bucket_name):
        print(f"[INFO] Deleting bucket: {bucket_name}")
        self.client.delete_bucket(Bucket=bucket_name)
        print("[SUCCESS] Bucket deleted.")
