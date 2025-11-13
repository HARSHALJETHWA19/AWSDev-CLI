import argparse
from awsdevctl.ec2 import EC2Manager
from awsdevctl.s3 import S3Manager
from awsdevctl.lambda_fn import LambdaManager

def main():
    parser = argparse.ArgumentParser(description="AWS DevOps Automation CLI")
    sub = parser.add_subparsers(dest="service")

    # ---------------------------- EC2 ----------------------------
    ec2 = sub.add_parser("ec2")
    ec2_sub = ec2.add_subparsers(dest="action")

    create = ec2_sub.add_parser("create")
    create.add_argument("--ami", default="ami-0c02fb55956c7d316")
    create.add_argument("--type", default="t2.micro")
    create.add_argument("--key")

    ec2_sub.add_parser("list")

    term = ec2_sub.add_parser("terminate")
    term.add_argument("instance_id")

    # ---------------------------- S3 ----------------------------
    s3 = sub.add_parser("s3")
    s3_sub = s3.add_subparsers(dest="action")

    create_b = s3_sub.add_parser("create")
    create_b.add_argument("bucket")

    s3_sub.add_parser("list")

    del_b = s3_sub.add_parser("delete")
    del_b.add_argument("bucket")

    # -------------------------- Lambda --------------------------
    lam = sub.add_parser("lambda")
    lam_sub = lam.add_subparsers(dest="action")

    lam_create = lam_sub.add_parser("create")
    lam_create.add_argument("name")
    lam_create.add_argument("file")

    lam_sub.add_parser("list")

    lam_delete = lam_sub.add_parser("delete")
    lam_delete.add_argument("name")

    args = parser.parse_args()

    if args.service == "ec2":
        m = EC2Manager()
        if args.action == "create":
            m.create(args.ami, args.type, args.key)
        elif args.action == "list":
            print(m.list())
        elif args.action == "terminate":
            m.terminate(args.instance_id)

    elif args.service == "s3":
        m = S3Manager()
        if args.action == "create":
            m.create(args.bucket)
        elif args.action == "list":
            print(m.list())
        elif args.action == "delete":
            m.delete(args.bucket)

    elif args.service == "lambda":
        m = LambdaManager()
        if args.action == "create":
            m.create(args.name, args.file)
        elif args.action == "list":
            print(m.list())
        elif args.action == "delete":
            m.delete(args.name)

if __name__ == "__main__":
    main()
