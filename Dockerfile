FROM public.ecr.aws/lambda/python:3.11

# Copy application code
COPY lambda_function.py ${LAMBDA_TASK_ROOT}

RUN yum install -y gcc gcc-c++ make

# Install dependencies
COPY requirements.txt .

# Install Python dependencies into Lambda task root
RUN pip install --upgrade pip \
    && pip install -r requirements.txt

# Command to run the Lambda function
CMD ["lambda_function.lambda_handler"]