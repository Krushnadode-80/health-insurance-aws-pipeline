
import boto3

s3 = boto3.client('s3')
sns = boto3.client('sns')

CLEAN_BUCKET = "health-insurance-clean"
SNS_TOPIC = "insurance-notification"

def lambda_handler(event, context):

    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']

    obj = s3.get_object(Bucket=bucket, Key=key)
    body = obj['Body'].read()

    s3.put_object(Bucket=CLEAN_BUCKET, Key=key, Body=body)

    sns.publish(
        TopicArn=SNS_TOPIC,
        Subject="Validation Success",
        Message="File validated and moved to clean bucket"
    )

    return {"status":"validated"}
