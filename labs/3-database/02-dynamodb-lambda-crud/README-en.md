<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 02 — DynamoDB Serverless CRUD: API Gateway & Lambda (Boto3)

![Domain](https://img.shields.io/badge/Domain-Database-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Intermediate-F59E0B?style=flat-square)
![Type](https://img.shields.io/badge/Type-Full--Stack%20Serverless-232F3E?style=flat-square)

## 🚀 Summary

End-to-end serverless full-stack CRUD application backed by **Amazon DynamoDB**. The architecture connects a static HTML/CSS/JS web frontend on **Amazon S3** to an **Amazon API Gateway** HTTP API proxying requests to **AWS Lambda (Python/Boto3)** for `Create`, `Read`, `Update`, and `Delete` operations with pay-per-use scaling.

---

## 💼 Real-World Use Case

- **Industry:** E-commerce / Internal Enterprise Tools
- **Problem:** An internal product catalog runs on a dedicated virtual server with a self-managed relational database, creating fixed idle hosting costs, weekly OS patching overhead, and bottlenecks during sudden traffic bursts.
- **Solution:** Refactor into a fully serverless event-driven architecture: serve static UI assets from **Amazon S3**, expose REST routes through **API Gateway**, process business logic in **AWS Lambda (Boto3)**, and persist records in **Amazon DynamoDB** with On-Demand capacity.

---

## 🎯 Learning Objectives

- Model an **Amazon DynamoDB** table with a String `id` partition key in On-Demand capacity mode.
- Implement a hardened Python **AWS Lambda** backend ([src/backend/lambda_function.py](./src/backend/lambda_function.py)) using Boto3 (`put_item`, `get_item`, `update_item`, `delete_item`, paginated `scan`) with conditional writes and structured logging.
- Configure **Amazon API Gateway** HTTP API routes and **CORS** headers for cross-origin browser requests.
- Host an XSS-safe static frontend ([src/frontend/](./src/frontend/)) consuming the API via `fetch()`.

---

## 🛠️ AWS Services Used

| Service | Role in Lab |
| --- | --- |
| **Amazon DynamoDB** | Managed NoSQL key-value/document database storing product records. |
| **AWS Lambda** | Stateless Python/Boto3 compute layer handling REST CRUD operations. |
| **Amazon API Gateway** | Managed HTTP API entry point handling routing, stages, and CORS. |
| **Amazon S3** | Durable static web hosting for the HTML/CSS/JS frontend. |

---

## 🏗️ Solution Architecture

<div align="center">
  <img src="./assets/architecture-dynamodb-lambda-crud.drawio.webp" alt="Serverless CRUD architecture with S3 frontend, API Gateway, AWS Lambda, and DynamoDB" width="700">
</div>

---

## 🔒 Security & Well-Architected

- **Controls implemented in this lab:**
  - Backend [src/backend/lambda_function.py](./src/backend/lambda_function.py) reads `TABLE_NAME` and `ALLOWED_ORIGIN` from environment variables (no hardcoded table names or wildcard CORS in production), uses `ConditionExpression` to avoid race conditions, paginates `scan`, and handles `ClientError` cleanly.
  - Frontend [src/frontend/script.js](./src/frontend/script.js) builds DOM elements via `document.createElement` and `textContent` (eliminating DOM XSS) and uses `encodeURIComponent` with a sanitized `<YOUR_API_GATEWAY_URL>` placeholder.
  - Lambda execution trust policy ([src/backend/trust-policy.json](./src/backend/trust-policy.json)) is scoped to `lambda.amazonaws.com`.
- **Production Hardening:**
  - Place **Amazon CloudFront + Origin Access Control (OAC)** in front of a **private S3 bucket** (eliminating public S3 website hosting) and enforce HTTPS.
  - Add **Amazon Cognito JWT Authorizer** and **AWS WAF** + throttling on API Gateway; replace `table.scan()` with indexed `Query` patterns and enable **DynamoDB Point-in-Time Recovery (PITR)** + KMS encryption.

---

## 🖥️ Lab Steps

### 1. 📋 DynamoDB Table Provisioning

- **Action:** Created an On-Demand DynamoDB table with Partition Key `id` (`String`).

### 2. 🧠 Lambda Backend & Least-Privilege IAM Role

- **Action:** Created the Lambda execution role using [src/backend/trust-policy.json](./src/backend/trust-policy.json) and attached least-privilege DynamoDB permissions scoped to the target table ARN.
- **Implementation:** Deployed [src/backend/lambda_function.py](./src/backend/lambda_function.py) setting `TABLE_NAME` and `ALLOWED_ORIGIN` as Lambda environment variables.

### 3. 🌐 API Gateway Routing & CORS

- **Action:** Configured an API Gateway HTTP API with routes for `GET /produtos`, `POST /produtos`, `GET /produtos/{id}`, `PUT /produtos/{id}`, and `DELETE /produtos/{id}`, plus explicit CORS headers for the frontend origin.

### 4. 💻 Static Frontend Deployment

- **Action:** Configured `<YOUR_API_GATEWAY_URL>` in [src/frontend/script.js](./src/frontend/script.js) and deployed [src/frontend/index.html](./src/frontend/index.html), [src/frontend/style.css](./src/frontend/style.css), and `script.js` to Amazon S3 to validate full CRUD operations end to end.

---

## 📸 Execution Evidence

### 1. Product Manager web interface executing CRUD operations against DynamoDB via API Gateway

<img src="./assets/Gerenciador-de-Produtos.webp" alt="Product Manager web interface performing serverless CRUD operations on DynamoDB" width="100%">

> [!IMPORTANT]
> Real API Gateway invoke URLs were replaced with placeholders following security best practices.

---

## 💡 Key Learnings

- **Zero idle compute overhead:** Combining S3, API Gateway, Lambda, and On-Demand DynamoDB eliminates server patching and charges strictly per request.
- **Explicit IAM least privilege:** Lambda starts with zero DynamoDB access; scoping IAM actions to the specific table ARN enforces defense in depth.
- **Secure full-stack boundaries:** Avoiding `innerHTML` with API responses prevents DOM XSS, while DynamoDB `ConditionExpression` prevents concurrent overwrite bugs.

---

## 💰 Cost Awareness & Cleanup

| Resource | Free Tier? | Estimated Cost |
| --- | --- | --- |
| AWS Lambda | ✅ 1M requests/mo (always free) | $0.00 |
| Amazon API Gateway | ✅ 1M HTTP API calls/mo (12 months) | $0.00 |
| Amazon DynamoDB | ✅ 25 GB storage (always free) | $0.00 |
| Amazon S3 | ✅ 5 GB storage (12 months) | $0.00 |
| **Estimated Total** | | **$0.00** |

**Teardown checklist:**

1. Delete the **API Gateway** HTTP API.
2. Delete the **AWS Lambda** function, its CloudWatch Log Group, and custom IAM Role.
3. Delete the **DynamoDB** table and empty/delete the **S3** bucket.

---

## 🔗 References

- [Amazon DynamoDB Developer Guide](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html)
- [Working with HTTP APIs — Amazon API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api.html)
- [AWS Lambda with Python (Boto3)](https://docs.aws.amazon.com/lambda/latest/dg/lambda-python.html)
- [Technical Walkthrough: Serverless CRUD with DynamoDB, API Gateway & Lambda](https://labs.caiocesar.tec.br/post/crud-serverless-com-dynamodb-api-gateway-e-lambda-boto3-or-laboratorio-aws)

---

## 🏷️ Competencies Demonstrated

`DynamoDB` `Lambda` `API Gateway` `Boto3` `Python` `S3 Static Website` `CORS` `REST API` `Serverless` `🟡 Intermediate`

---

[← Back to Index](../../../README-en.md)
