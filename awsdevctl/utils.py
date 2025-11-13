from botocore.exceptions import ClientError

def safe_execute(func):
    """Decorator for handling AWS ClientError safely."""
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ClientError as e:
            print(f"[ERROR] AWS Error: {e}")
            return None
        except Exception as ex:
            print(f"[ERROR] Unexpected Error: {ex}")
            return None
    return wrapper
