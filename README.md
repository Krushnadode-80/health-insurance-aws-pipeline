🏥 Health Insurance Data Pipeline (AWS Data Engineering Project)
📌 Project Overview

This project demonstrates a serverless health insurance data processing pipeline built on AWS.
The pipeline ingests healthcare datasets, performs automated data cleaning using AWS Glue, applies risk-based insurance prediction through AWS Lambda, and stores the processed output in Amazon S3.

The primary objective of this project is to showcase event-driven data engineering architecture, automated ETL workflows, and cloud-based data processing used in modern analytics systems.

🏗 Architecture
S3 Input
   ↓
AWS Glue
   ↓
S3 Clean
   ↓
AWS Lambda
   ↓
S3 Output
   ↓
SNS Email Notification

⚙️ Technologies Used
Layer	Technology
Data Storage	Amazon S3
Data Processing	AWS Glue (PySpark)
Serverless Compute	AWS Lambda
Event Notification	Amazon SNS
Cloud Platform	Amazon Web Services
Programming	Python
📊 Dataset Description

The dataset represents health-related attributes of individuals used for insurance risk assessment.

Dataset Fields

PatientID

Age

BMI

Blood Pressure

Sugar Level

Cholesterol

These attributes are used to determine risk category and insurance eligibility.

🚀 Pipeline Workflow
Step 1 — Data Upload

Healthcare datasets are uploaded to the Amazon S3 Input bucket.

Example location:

s3://health-insurance-input/
Step 2 — Data Cleaning

An AWS Glue ETL job automatically processes the raw dataset.

The Glue job:

Reads CSV data from S3

Removes invalid or missing records

Standardizes the dataset

Clean data is stored in:

s3://health-insurance-clean/
Step 3 — Prediction Processing

After cleaning, an AWS Lambda function is triggered.

The Lambda function:

Calculates a risk score

Determines risk category

Generates insurance decision

Estimates suggested premium

Step 4 — Output Storage

The prediction results are saved in the output bucket.

s3://health-insurance-output/

Example output file:

prediction_20260322_114500.csv
Step 5 — Notification

Once processing is complete, Amazon SNS sends an email notification indicating successful prediction and dataset generation.

📈 Use Cases

This pipeline simulates real-world insurance analytics systems used by healthcare and insurance companies.

Possible applications include:

Insurance eligibility evaluation

Health risk analysis

Premium estimation models

Healthcare analytics dashboards

🧠 Data Engineering Concepts Demonstrated

This project demonstrates important data engineering practices:

Cloud Data Lake Architecture

Event-Driven Pipelines

Serverless Data Processing

Automated ETL Pipelines

Data Validation and Transformation

Cloud-based Data Processing

📷 Sample Output

Processed data is stored in:

S3 → health-insurance-output/

The output dataset includes prediction fields such as:

RiskScore
RiskCategory
InsuranceDecision
SuggestedPremium

This dataset can be used for analytics, reporting, or dashboard visualization.

👨‍💻 Author

Krushna Dode

Data Engineering | Python | AWS | PySpark | SQL

GitHub
https://github.com/Krushnadode-80