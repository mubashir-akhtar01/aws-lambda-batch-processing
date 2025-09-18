import boto3
import joblib
import json
import statsmodels.api as sm
import pandas as pd
import io
import os
from dotenv import load_dotenv

def lambda_handler(event, context):

    load_dotenv() 

    s3_client = boto3.client('s3')

    bucket_name = os.getenv('S3_BUCKET')
    model_key = os.getenv('S3_MODEL_KEY')
    local_model_path = '/tmp/Regression_model.pkl'
    train_data_csv_key = os.getenv('TRAIN_DATA_CSV_KEY')
    predicted_data_csv_key = os.getenv('PREDICTED_DATA_CSV_KEY')
    local_csv_path = '/tmp/assets.csv'

    try:

        s3_client.download_file(bucket_name, train_data_csv_key, local_csv_path)
        df = pd.read_csv(local_csv_path)

        s3_client.download_file(bucket_name, model_key, local_model_path)
        model = joblib.load(local_model_path)

        features = df.drop(columns=["SID"])
        features_with_const = sm.add_constant(features)
        preds = model.predict(features_with_const)
        df['prediction'] = preds

        csv_buffer = io.StringIO()
        df.to_csv(csv_buffer, index=False)
        s3_client.put_object(Bucket=bucket_name, Key=predicted_data_csv_key, Body=csv_buffer.getvalue(), ContentType='text/csv')

        return {
            'statusCode': 200,
            'body': f'Predictions saved to {predicted_data_csv_key}'
        }



    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
        
