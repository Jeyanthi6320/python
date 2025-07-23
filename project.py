import requests
import boto3
import os
import json

bucket_name = "99654610"  
region = "ap-south-1"  

url = "https://www.milkymist.com/"  
response = requests.get(url)

if response.status_code == 200:
    html_content = response.text
    with open("index.html", "w", encoding='utf-8') as f:
        f.write(html_content)
    print("Website content file created successfully.")
else:
    print("Failed to fetch content. Status Code:", response.status_code)
    exit()

s3 = boto3.client('s3', region_name=region)

try:
    if region == 'ap-south-1':
        s3.create_bucket(Bucket=bucket_name)
    else:
        s3.create_bucket(
            Bucket=bucket_name,
            CreateBucketConfiguration={'LocationConstraint': region}
        )
    print(f"Bucket '{bucket_name}' created.")
except s3.exceptions.BucketAlreadyOwnedByYou:
    print(f"Bucket '{bucket_name}' already exists and owned by you.")

s3.upload_file("index.html", bucket_name, "index.html", ExtraArgs={'ContentType': 'text/html'})
print("file Uploaded")

try:
    s3.put_public_access_block(
        Bucket=bucket_name,
        PublicAccessBlockConfiguration={
            'BlockPublicAcls': False,
            'IgnorePublicAcls': False,
            'BlockPublicPolicy': False,
            'RestrictPublicBuckets': False
        }
    )
    print("Block Public Access disabled for the bucket.")
except Exception as e:
    print("Failed to disable Block Public Access:", e)
    exit()

policy = {
    "Version": "2012-10-17",
    "Statement": [{
        "Sid": "PublicReadGetObject",
        "Effect": "Allow",
        "Principal": "*",
        "Action": "s3:GetObject",
        "Resource": f"arn:aws:s3:::{bucket_name}"
    }]
}

try:
    s3.put_bucket_policy(Bucket=bucket_name, Policy=json.dumps(policy))
    print("Public read bucket policy added.")
except Exception as e:
    print("Failed to add bucket policy:", e)
    exit()

s3_website = boto3.client('s3', region_name=region)
s3_website.put_bucket_website(
    Bucket=bucket_name,
    WebsiteConfiguration={
        'IndexDocument': {'Suffix': 'index.html'},
        'ErrorDocument': {'Key': 'index.html'}
    }
)
print("Static website hosting enabled.")

# website_url = f"http://{bucket_name}.s3-website-{region}.amazonaws.com"
# print("🌐 Your static website is available at:", website_url)
