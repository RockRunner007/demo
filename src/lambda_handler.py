import json
import boto3
import twitchirc 
import twilio
from botocore.config import Config
from botocore.exceptions import ClientError

s3 = boto3.client('s3', config=Config(connect_timeout=5, read_timeout=10))

def lambda_handler(event, context):

    try: 
        response = s3.put_object(
                Body=b'incoming!',
                Bucket='arn:aws:s3::{account}:accesspoint/muyuekhu5pmn5.mrap',
                Key='accesspoint/incoming.txt',
                ExpectedBucketOwner=context.invoked_function_arn.split(':')[4]
                )
        return {
            'statusCode': 200,
            'body': json.dumps(response)
        }
    except ClientError as error:
        raise error