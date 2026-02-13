📤 Serverless File Upload API using AWS Lambda, API Gateway & S3
This project implements a serverless image upload API using AWS services. The API accepts an image in Base64 format and stores it in an Amazon S3 bucket.

🚀 Architecture

Client (Postman / App)
⬇
API Gateway (HTTP API)
⬇
AWS Lambda (Python function)
⬇
Amazon S3 (stores uploaded image)

🛠️ Services Used
- AWS Lambda (Python)
- Amazon API Gateway
- Amazon S3
- IAM Role
- Postman (for testing)

📁 Project Workflow (Step-by-Step)
Step 1: Create S3 Bucket
1. Go to AWS Console → S3
2. Click Create bucket
3. Enter bucket name (example: velsync-upload-rohit)
4. Disable Block Public Access (optional)
5. Click Create bucket

Step 2: Create IAM Role
1. Go to IAM → Roles
2. Click Create Role
3. Select AWS Service → Lambda
4. Attach policy:
AmazonS3FullAccess
5. Click Create Role

Step 3: Create Lambda Function
1. Go to Lambda → Create Function
2. Select Author from scratch
3. Runtime: Python 3.10
4. Attach IAM role created earlier

Step 4: Add Lambda Code

Paste this code:

import json
import base64
import boto3
import uuid

s3 = boto3.client('s3')

BUCKET_NAME = "your-bucket-name"

def lambda_handler(event, context):
    
    try:
        body = json.loads(event['body'])
        
        image_data = body['image']
        
        image_bytes = base64.b64decode(image_data + "===")
        
        file_name = str(uuid.uuid4()) + ".jpg"
        
        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=file_name,
            Body=image_bytes,
            ContentType="image/jpeg"
        )
        
        return {
            'statusCode': 200,
            'body': json.dumps({
                'message': 'Image uploaded successfully',
                'file_name': file_name
            })
        }
        
    except Exception as e:
        
        return {
            'statusCode': 500,
            'body': json.dumps(str(e))
        }


Click Deploy

Step 5: Create API Gateway
1. Go to API Gateway
2. Click Create API
3. Select HTTP API
4. Connect Lambda function
5. Create route:
POST /upload
6. Deploy API

Step 6: Get API Endpoint
Example:
https://abc123.execute-api.us-east-1.amazonaws.com/lambda-stage/upload

🧪 Testing using Postman
Method:
POST

URL:
https://your-api-id.execute-api.us-east-1.amazonaws.com/lambda-stage/upload

Body → raw → JSON:
{
  "image": "BASE64_IMAGE_STRING"
}

✅ Expected Response
{
  "message": "Image uploaded successfully",
  "file_name": "random-id.jpg"
}

📂 Output
Uploaded image will be stored in:
AWS S3 → Your Bucket → Objects

📸 Screenshots to Include in GitHub
Add screenshots of:
- Lambda function
<img width="1898" height="1047" alt="Screenshot 2026-02-13 154755" src="https://github.com/user-attachments/assets/2cfe7600-dd59-434c-b0c5-9f7c13d444b1" />

- API Gateway route
<img width="1896" height="1040" alt="Screenshot 2026-02-13 161531" src="https://github.com/user-attachments/assets/5b685d17-0b92-4262-8baf-1501ee19e8a5" />

- Postman response
<img width="1911" height="1090" alt="Screenshot 2026-02-13 163327" src="https://github.com/user-attachments/assets/3f97066a-809f-4b4d-ab72-25e5d7e33566" />

- S3 bucket objects
<img width="1910" height="1033" alt="Screenshot 2026-02-13 153805" src="https://github.com/user-attachments/assets/dd6b5e3c-de6f-4421-a12b-cf768a69ff1b" />


📚 Learning Outcomes
- Serverless architecture implementation
- AWS Lambda integration with S3
- API Gateway setup
- Handling Base64 image upload
- Cloud-based backend development

Velsync Intern
Rohit Jongra
Cloud Computing & DevOps Internship
