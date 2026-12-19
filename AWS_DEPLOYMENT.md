# Week 9 AWS Lambda & API Gateway Deployment Evidence

- **Student Name:** Ishan Paudel
- **Student ID:** c7576136
- **AWS Region:** ap-southeast-2
- **Lambda Function Name:** ccd-calculator-lambda
- **API Gateway Invoke URL:** https://qcb9kb638c.execute-api.ap-southeast-2.amazonaws.com
- **Cleanup Confirmed (API Gateway & Lambda Deleted):** Yes

## Reflection & Observations

1. Live test before cleanup: `curl -i -X POST -H 'Content-Type: application/json' -d '{"a":10,"b":2,"op":"add"}' https://qcb9kb638c.execute-api.ap-southeast-2.amazonaws.com/calc` returned HTTP 200 and `{"a":10.0,"b":2.0,"op":"add","result":12.0}`. The endpoint is no longer live after deletion.

2. Lambda charges for requests and execution duration (with memory affecting compute cost), rather than charging for a running EC2 instance even when idle. Elastic Beanstalk uses underlying resources such as EC2, which can incur charges while provisioned.

3. The Lambda execution role used AWSLambdaBasicExecutionRole for CloudWatch Logs. API Gateway invoked the function through Lambda's resource-based invoke permission; the execution role governs what the function can do.

4. A cold start occurs when Lambda must initialize a new execution environment before running the handler. It adds latency, especially after inactivity or when scaling to new environments.

5. After deletion, the API Gateway console reported the API deleted and showed 0 APIs. The Lambda console reported the function deleted. The generated execution role was also deleted in IAM.
