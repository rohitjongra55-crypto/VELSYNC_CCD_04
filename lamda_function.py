import json
import base64
import boto3
import uuid

s3 = boto3.client('s3')
BUCKET_NAME = "serverless-image-upload-yourname"

def lambda_handler(event, context):
    try:
        body = json.loads(event['body'])
        image_base64 = body['image']

        image_bytes = base64.b64decode(image_base64)

        file_name = f"{uuid.uuid4()}.jpg"

        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=file_name,
            Body=image_bytes,
            ContentType='image/jpeg'
        )

        return {
            'statusCode': 200,
            'body': json.dumps({
                'message': 'Image uploaded successfully',
                'file': file_name
            })
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps(str(e))
        }