import boto3

def lambda_handler(event, context):
    sts = boto3.client('sts')
    return sts.get_caller_identity()
