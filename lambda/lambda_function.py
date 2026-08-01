import boto3
import datetime
import time

def lambda_handler(event, context):
    
    # ── Configuration ──
    EC2_INSTANCE_ID = 'i-09b27d3d69981fc81'
    S3_BUCKET       = 'mongodb-backup-gpi'
    SNS_TOPIC_ARN   = 'arn:aws:sns:ap-south-1:717271748322:mongodb-backup-alerts'
    TIMESTAMP       = datetime.datetime.now().strftime('%Y-%m-%d_%H-%M')
    BACKUP_NAME     = f'mongodb-backup-{TIMESTAMP}'

    # ── AWS Clients ──
    ssm = boto3.client('ssm', region_name='ap-south-1')
    sns = boto3.client('sns', region_name='ap-south-1')

    # ── Backup Shell Script ──
    command = f"""
    mongodump --out /tmp/{BACKUP_NAME}
    tar -czf /tmp/{BACKUP_NAME}.tar.gz /tmp/{BACKUP_NAME}
    aws s3 cp /tmp/{BACKUP_NAME}.tar.gz s3://{S3_BUCKET}/backups/{BACKUP_NAME}.tar.gz
    rm -rf /tmp/{BACKUP_NAME} /tmp/{BACKUP_NAME}.tar.gz
    echo "Backup completed successfully"
    """

    try:
        # ── Send Command to EC2 via SSM ──
        response = ssm.send_command(
            InstanceIds=[EC2_INSTANCE_ID],
            DocumentName='AWS-RunShellScript',
            Parameters={'commands': [command]},
            Comment=f'MongoDB backup {TIMESTAMP}'
        )

        command_id = response['Command']['CommandId']

        # ── Wait for Command to Complete ──
        time.sleep(15)

        # ── Check Command Status ──
        result = ssm.get_command_invocation(
            CommandId=command_id,
            InstanceId=EC2_INSTANCE_ID
        )

        status = result['Status']

        # ── Send Success Email via SNS ──
        sns.publish(
            TopicArn=SNS_TOPIC_ARN,
            Subject='✅ MongoDB Backup Successful',
            Message=f'''
Hello,

Your MongoDB backup has completed successfully!

Backup Details:
- Backup Name  : {BACKUP_NAME}
- Status       : {status}
- S3 Location  : s3://{S3_BUCKET}/backups/{BACKUP_NAME}.tar.gz
- Timestamp    : {TIMESTAMP}

Regards,
Automated MongoDB Backup System
Cloud Counselage GPI Project
            '''
        )

        return {
            'statusCode': 200,
            'body': f'Backup {status} - {BACKUP_NAME}'
        }

    except Exception as e:

        # ── Send Failure Email via SNS ──
        sns.publish(
            TopicArn=SNS_TOPIC_ARN,
            Subject='❌ MongoDB Backup Failed',
            Message=f'''
Hello,

Your MongoDB backup has FAILED!

Error Details:
- Timestamp : {TIMESTAMP}
- Error     : {str(e)}

Please check your AWS Lambda CloudWatch logs for more details.

Regards,
Automated MongoDB Backup System
Cloud Counselage GPI Project
            '''
        )

        return {
            'statusCode': 500,
            'body': f'Backup failed: {str(e)}'
        }
