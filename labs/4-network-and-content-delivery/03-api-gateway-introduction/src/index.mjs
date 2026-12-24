const faqPayload = {
  service: "lambda",
  reference: "https://aws.amazon.com/lambda/faqs/",
  questions: [
    {
      q: "What is AWS Lambda?",
      a: "AWS Lambda lets you run code without provisioning or managing servers. You pay only for the compute time you consume, and Lambda scales automatically with high availability."
    },
    {
      q: "What events can trigger an AWS Lambda function?",
      a: "Lambda responds natively to Amazon S3, DynamoDB Streams, SQS, SNS, EventBridge, API Gateway, Kinesis, Cognito, and custom application events."
    },
    {
      q: "How does AWS Lambda isolate and secure execution?",
      a: "Each execution environment runs inside an isolated Firecracker microVM with IAM execution roles providing short-lived credentials via STS."
    },
    {
      q: "Which modern runtimes does AWS Lambda support?",
      a: "AWS Lambda supports managed runtimes including Node.js 20/22, Python 3.12/3.13, Java 21, .NET 8, Ruby, as well as custom runtimes via OS-only AL2023 and container images."
    },
    {
      q: "Why should Lambda functions be stateless?",
      a: "Stateless design allows Lambda to scale horizontally on demand while persisting application state in managed services such as DynamoDB, S3, or Aurora."
    }
  ]
};

export const handler = async () => {
  const index = Math.floor(Math.random() * faqPayload.questions.length);
  const selected = faqPayload.questions[index];

  return {
    statusCode: 200,
    headers: {
      "Content-Type": "application/json",
      "Cache-Control": "no-store"
    },
    body: JSON.stringify({
      service: faqPayload.service,
      reference: faqPayload.reference,
      ...selected
    })
  };
};
