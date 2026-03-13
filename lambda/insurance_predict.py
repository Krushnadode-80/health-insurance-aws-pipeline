
import boto3
import csv
import io
from datetime import datetime

s3=boto3.client('s3')
sns=boto3.client('sns')

OUTPUT_BUCKET="health-insurance-output"

def risk(age,bmi,bp,sugar,chol):
    return age*0.1 + bmi*0.3 + bp*0.25 + sugar*0.2 + chol*0.15

def category(score):
    if score>180:
        return "High"
    elif score>120:
        return "Medium"
    else:
        return "Low"

def lambda_handler(event,context):

    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']

    obj=s3.get_object(Bucket=bucket,Key=key)
    data=obj['Body'].read().decode()

    reader=csv.DictReader(io.StringIO(data))
    rows=list(reader)

    out=[]

    for r in rows:

        score=risk(
        float(r["Age"]),
        float(r["BMI"]),
        float(r["BloodPressure"]),
        float(r["SugarLevel"]),
        float(r["Cholesterol"])
        )

        cat=category(score)

        decision="Approved" if cat=="Low" else "Manual Review" if cat=="Medium" else "Reject"

        premium=6000 if cat=="Low" else 12000 if cat=="Medium" else 20000

        r["RiskScore"]=round(score,2)
        r["RiskCategory"]=cat
        r["InsuranceDecision"]=decision
        r["SuggestedPremium"]=premium

        out.append(r)

    ts=datetime.now().strftime("%Y%m%d_%H%M%S")

    key_out=f"predicted/prediction_{ts}.csv"

    output=io.StringIO()
    writer=csv.DictWriter(output,fieldnames=out[0].keys())
    writer.writeheader()
    writer.writerows(out)

    s3.put_object(Bucket=OUTPUT_BUCKET,Key=key_out,Body=output.getvalue())

    return {"status":"done"}
