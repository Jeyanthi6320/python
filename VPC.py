import boto3

ec2 = boto3.client('ec2', region_name='eu-north-1')  

vpc_response = ec2.create_vpc(CidrBlock='10.0.0.0/16')
vpc_id = vpc_response['Vpc']['VpcId']

ec2.create_tags(Resources=[vpc_id], 
                Tags=[{"Key": "Name", "Value": "MyVPC"}])

subnet_response = ec2.create_subnet(

    VpcId=vpc_id,
    CidrBlock='10.0.1.0/24',
    AvailabilityZone='eu-north-1a',
    TagSpecifications=[
        {
             'ResourceType': 'subnet',
             'Tags': [{'Key': 'Name', 'Value': 'Subnet-1'}]
         }
     ]  
    )
subnet_id = subnet_response['Subnet']['SubnetId']

sg_response = ec2.create_security_group(
    GroupName='ec2-SG',
    Description='Allow SSH',
    VpcId=vpc_id
)
sg_id = sg_response['GroupId']

ec2.authorize_security_group_ingress(
    GroupId=sg_id,
    IpPermissions=[
        {
            'IpProtocol': 'tcp',
            'FromPort': 22,
            'ToPort': 22,
            'IpRanges': [{'CidrIp': '0.0.0.0/0'}]
        }
    ]
)

instance_response = ec2.run_instances(
    ImageId='ami-0b4fbd58a32e7ef15',  
    InstanceType='t3.micro',
    MaxCount=1,
    MinCount=1,
    SubnetId=subnet_id,
    SecurityGroupIds=[sg_id],
    KeyName='key-stock-1',  
)

instance_id = instance_response['Instances'][0]['InstanceId']

ec2.create_tags(
    Resources=[instance_id],
    Tags=[{'Key': 'Name', 'Value': 'server-1'}]
)
