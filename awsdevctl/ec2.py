import boto3
from .utils import safe_execute

class EC2Manager:
    
    def __init__(self, region="us-east-1"):
        self.client = boto3.client("ec2", region_name=region)

    @safe_execute
    def create(self, image_id, instance_type, key_name=None):
        params = {
            "ImageId": image_id,
            "InstanceType": instance_type,
            "MinCount": 1,
            "MaxCount": 1
        }

        if key_name:
            params["KeyName"] = key_name

        print("[INFO] Launching EC2 instance...")
        resp = self.client.run_instances(**params)
        instance_id = resp["Instances"][0]["InstanceId"]
        print(f"[SUCCESS] EC2 instance created: {instance_id}")
        return instance_id

    @safe_execute
    def list(self):
        resp = self.client.describe_instances()
        instances = []

        for r in resp["Reservations"]:
            for i in r["Instances"]:
                instances.append({
                    "id": i["InstanceId"],
                    "state": i["State"]["Name"],
                    "type": i["InstanceType"],
                    "ip": i.get("PublicIpAddress")
                })

        return instances

    @safe_execute
    def terminate(self, instance_id):
        self.client.terminate_instances(InstanceIds=[instance_id])
        print(f"[SUCCESS] Terminated instance: {instance_id}")
