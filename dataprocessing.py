import boto3

sourcebucket = 'zz-source-bucket0101'
destinationbucket = 'zz-destination-bucket0101'

client = boto3.client(
    's3',
    aws_access_key_id='AKIA57VDLT3JWI5XL65X',
    aws_secret_access_key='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',
    region_name='ap-south-1'
)

def copy_to_destination_bucket(filename):
    client.copy_object(
        Bucket=destinationbucket,
        CopySource={'Bucket': sourcebucket, 'Key': filename},
        Key=filename
    )
    print(f"Copied {filename} to destination bucket")


def delete_from_source_bucket(filename):
    client.delete_object(
        Bucket=sourcebucket,
        Key=filename
    )
    print(f"Deleted {filename} from source bucket")


def process_files():
    response = client.list_objects_v2(Bucket=sourcebucket)

    if 'Contents' in response:
        for obj in response['Contents']:
            filename = obj['Key']
            copy_to_destination_bucket(filename)
            delete_from_source_bucket(filename)
    else:
        print("No files found in source bucket")


if __name__ == "__main__":
    print("Starting data processing...")
    process_files()
    print("Process completed.")