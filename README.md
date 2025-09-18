# AWS Lambda Function for Batch Processing

## This Lambda Function is a part of a AWS SageMaker Data Pipeline 

### This Lambda will triggers when Sagemaker completed it's EDA, Data Preprocessing, Feautre Enginnering and Model Training

### SageMaker Dump the Model to S3 and also Uploads the CSV to S3 bucket and when S3 recieves the CSV, this Lambda will trigger which get the Model and CSV from S3 and perform the Batch Processing and append the Predictions in new CSV and uploads it on S3

