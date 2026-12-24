<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 03 — Introduction to Amazon API Gateway

![Domain](https://img.shields.io/badge/Domain-Network%20%26%20Delivery-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Foundational-22C55E?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%2B%20Code-232F3E?style=flat-square)

## 🚀 Summary

Event-driven serverless microservice lab exposing an **AWS Lambda** function (Node.js ESM) through **Amazon API Gateway**. The architecture implements a stateless FAQ API that returns structured JSON responses over HTTPS with zero idle server cost and full execution observability via **Amazon CloudWatch Logs**.

---

## 💼 Real-World Use Case

- **Industry:** SaaS / Corporate Information Portals
- **Problem:** A low-volume FAQ microservice runs 24/7 on a dedicated EC2 instance, generating constant idle compute costs, manual OS patching overhead, and scaling bottlenecks during sudden traffic spikes.
- **Solution:** Migrate the endpoint to **Amazon API Gateway + AWS Lambda**. API Gateway terminates HTTPS requests and invokes Lambda on demand, executing in tens of milliseconds, returning JSON responses, and scaling automatically with zero cost when idle.

---

## 🎯 Learning Objectives

- Author an ES Module **AWS Lambda** function on Node.js 22 ([src/index.mjs](./src/index.mjs)) returning structured HTTP JSON payloads.
- Expose the function via an **Amazon API Gateway** REST API trigger and deploy it to a named stage (`myDeployment`).
- Verify end-to-end execution via both Lambda Console test events and the live HTTPS Invoke URL.
- Inspect invocation metrics, billed duration, and logs in **Amazon CloudWatch Logs**.

---

## 🛠️ AWS Services Used

| Service | Role in Lab |
| --- | --- |
| **Amazon API Gateway** | Managed HTTPS API front door handling routing, deployment stages, and Lambda proxy invocation. |
| **AWS Lambda** | Stateless Node.js compute executing the FAQ microservice on demand. |
| **Amazon CloudWatch Logs** | Captures invocation logs, execution duration, and memory telemetry. |

---

## 🏗️ Solution Architecture

<div align="center">
  <img src="./assets/architecture-api-gateway-introduction.drawio.webp" alt="Serverless API architecture connecting clients through Amazon API Gateway to AWS Lambda and CloudWatch Logs" width="700">
</div>

---

## 🔒 Security & Well-Architected

- **Controls implemented in this lab:**
  - [src/index.mjs](./src/index.mjs) uses strict ES Module syntax (`const`, `export const handler`), explicit `Content-Type` and `Cache-Control: no-store` headers, and zero external dependencies.
  - Execution logs are isolated per function in **CloudWatch Logs** without requiring SSH access to any compute host.
- **Production Hardening:**
  - Protect public endpoints with **IAM / Cognito / Lambda Authorizers**, **Usage Plans / Rate Throttling**, and **AWS WAF** to block automated scraping or abuse.
  - Configure explicit **CloudWatch Log Group retention** (e.g., 30–90 days) and KMS encryption, plus custom domain names with ACM TLS certificates.

---

## 🖥️ Lab Steps

### 1. ⚙️ Backend Function Provisioning (AWS Lambda)

- **Action:** Created a **Node.js 22.x** Lambda function deploying [src/index.mjs](./src/index.mjs), which selects a random AWS FAQ entry and returns a `200 OK` JSON response.

### 2. 🌐 API Gateway Trigger & Stage Deployment

- **Action:** Attached a **REST API** trigger from Amazon API Gateway to the Lambda function and deployed the stage (`myDeployment`) to generate the HTTPS Invoke URL.

### 3. 🔍 End-to-End Testing & CloudWatch Inspection

- **Action:** Validated local test events in the Lambda console, invoked the live HTTPS endpoint in a browser to verify JSON output, and inspected billed duration and log streams in **Amazon CloudWatch Logs**.

---

## 📸 Execution Evidence

### 1. Lambda functions overview

<img src="./assets/01-lambda-list.webp" alt="AWS Lambda console listing the deployed FAQ function" width="100%">

### 2. Function runtime and configuration settings

<img src="./assets/02-lambda-settings.webp" alt="AWS Lambda general configuration and Node.js runtime settings" width="100%">

### 3. Node.js handler source code in the Lambda editor

<img src="./assets/03-lambda-code.webp" alt="AWS Lambda code editor showing the Node.js FAQ handler" width="100%">

### 4. API Gateway trigger attached to Lambda

<img src="./assets/04-api-gateway-trigger.webp" alt="Amazon API Gateway REST trigger attached to the Lambda function" width="100%">

### 5. Deployed API stage and HTTPS Invoke URL

<img src="./assets/05-api-info.webp" alt="API Gateway trigger details showing deployed stage and HTTPS Invoke URL" width="100%">

### 6. Execution test confirming HTTP 200 JSON payload

<img src="./assets/06-execution-test.webp" alt="Lambda execution test result returning HTTP 200 and JSON body" width="100%">

### 7. CloudWatch Log Groups created for the function

<img src="./assets/07-cloudwatch-logs.webp" alt="Amazon CloudWatch Log Groups panel for the Lambda function" width="100%">

### 8. Log stream displaying request ID and billed duration

<img src="./assets/08-log-stream.webp" alt="CloudWatch Log Stream showing invocation output and billed milliseconds" width="100%">

> [!IMPORTANT]
> Account identifiers and live Invoke URLs were masked following security best practices.

---

## 💡 Key Learnings

- **Pay-per-millisecond serverless compute:** AWS Lambda eliminates idle compute billing and automatically scales concurrent invocations during bursts.
- **Managed API front door:** API Gateway abstracts HTTPS termination, routing, throttling, and stage management from backend code.
- **Log-first observability:** In stateless serverless architectures, CloudWatch Logs and structured invocation metrics replace host-level SSH debugging.

---

## 💰 Cost Awareness & Cleanup

| Resource | Free Tier? | Estimated Cost |
| --- | --- | --- |
| AWS Lambda | ✅ 1M requests/mo (always free) | $0.00 |
| Amazon API Gateway | ✅ 1M REST calls/mo (12 months) | $0.00 |
| Amazon CloudWatch Logs | ✅ 5 GB ingestion/storage (always free) | $0.00 |
| **Estimated Total** | | **$0.00** |

**Teardown checklist:**

1. Delete the **Amazon API Gateway** REST API (prevents unsolicited bot traffic against open endpoints).
2. Delete the **AWS Lambda** function, its execution IAM Role, and its **CloudWatch Log Group**.

---

## 🔗 References

- [What Is Amazon API Gateway?](https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html)
- [Using AWS Lambda with Amazon API Gateway](https://docs.aws.amazon.com/lambda/latest/dg/services-apigateway.html)
- [Building Lambda Functions with Node.js](https://docs.aws.amazon.com/lambda/latest/dg/lambda-nodejs.html)

---

## 🏷️ Competencies Demonstrated

`Amazon API Gateway` `AWS Lambda` `Serverless` `REST API` `Node.js` `CloudWatch Logs` `🟢 Foundational`

---

[← Back to Index](../../../README-en.md)
