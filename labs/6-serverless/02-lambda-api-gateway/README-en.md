<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 02 — API Gateway Stages & Lambda Aliases

![Domain](https://img.shields.io/badge/Domain-Serverless-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Intermediate-F59E0B?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%2B%20Code-232F3E?style=flat-square)

## 🚀 Summary

Serverless DevOps and Blue/Green Deployment: In this lab, I implemented secure code update strategies using **AWS Lambda** and **Amazon API Gateway**. I configured the use of immutable **Versions** and **Aliases** (PROD/DEV) to control the application lifecycle. Additionally, I used **Stage Variables** in API Gateway to route traffic dynamically, allowing a single API to point to different Lambda versions depending on the URL accessed, ensuring zero-downtime deployments and safe testing in development environments.

---

## 💼 Real-World Use Case

- **Industry:** Software Engineering and Microservices
- **Problem:** In a banking system project, developers were updating the same Lambda function used by live production customers. A poorly tested change crashed the payment service for hours because there was no separation between development work and stable production code.
- **Solution:** I restructured the deployment flow. Now, the Lambda has a frozen version ("version 1") associated with a **PROD Alias**. The API Gateway has two Stages: `/production` and `/development`. I configured a Stage Variable called `lambdaAlias`. When a customer accesses `/production`, the API uses this variable to call the `PROD` (stable) Alias. When a developer accesses `/development`, the API calls the `DEV` Alias (pointing to the latest `$LATEST` code). This completely isolates development errors from the critical production environment.

---

## 🎯 Learning Objectives

- Develop **AWS Lambda** functions with response logic integrated for API Gateway.
- Create and manage immutable **Versions** of Lambda functions.
- Implement **Aliases** (like `PROD` and `DEV`) to point to specific versions.
- Configure **Amazon API Gateway** to expose REST endpoints.
- Utilize **Stage Variables** in API Gateway (`${stageVariables.lambdaAlias}`) for dynamic routing.
- Validate the concept of Blue/Green Deployment by testing parallel production and development links.

---

## 🛠️ AWS Services Used

| Service | Task Role |
|---------|-----------|
| **AWS Lambda** | Backend processing with support for versioning and aliases. |
| **Amazon API Gateway** | Endpoint exposure and stage management (Stages). |
| **AWS IAM** | Permissions for API Gateway to invoke Lambda (Resource-based policy). |

---

## 🏗️ Solution Architecture

<div align="center">
  <img src="./assets/architecture-lambda-api-gateway.drawio.webp" alt="Deployment Architecture" width="700">
</div>

---

## 🔒 Security & Well-Architected

- **Controls implemented in this lab:**
  - Strict stage isolation using **immutable Lambda Versions**, **Aliases** (`dev` vs `prod`), and **API Gateway Stage Variables**, preventing `$LATEST` edits from leaking into production.
  - Environment-configurable CORS (`ALLOWED_ORIGIN`) in [src/lambda_function_dev.py](./src/lambda_function_dev.py) and [src/lambda_function_prod.py](./src/lambda_function_prod.py).
- **Production Hardening:**
  - Isolate `dev`, `staging`, and `prod` into **separate AWS Accounts** via AWS Organizations for full blast-radius and quota isolation.
  - Roll out releases with **Weighted Aliases (Canary/Linear)** managed by **AWS CodeDeploy** and automatic CloudWatch Alarm rollback.

---

## 🖥️ Lab Steps

### 1. ⚙️ Backend Preparation (Lambda)

- **Action:** I created a basic Python Lambda function.
- **Versioning:** I published "Version 1" (immutable) and created `PROD` (pointing to V1) and `DEV` (pointing to the `$LATEST` draft) Aliases.

### 2. 🛡️ Dynamic API Configuration

- **Action:** In API Gateway, I created a `/hello` resource and a GET method.
- **Routing:** Instead of selecting a fixed Lambda function name, I used the variable syntax: `MyFunction:${stageVariables.lambdaAlias}`. This lets the API decide which version to call at runtime.

### 3. 🔍 Stage Creation

- **Action:** I created two Stages: `production` and `development`.
- **Variables:** In the `production` stage, I defined `lambdaAlias` as `PROD`. In the `development` stage, I set it to `DEV`.

### 4. 🧰 Validation Testing

- **DEV Result:** When accessing the development link, I saw the draft messages I was editing in real-time.
- **PROD Result:** When accessing the production link, the system returned only the frozen message from Version 1, proving my recent edits did not affect the stable environment.

---

## 📸 Execution Evidence

<details>
<summary><b>📸 Expand all 20 execution screenshots</b></summary>

### 1. Creating the Lambda Function

<img src="./assets/01-create-lambda-function.webp" alt="Creating the Lambda Function" width="100%">

### 2. Lambda Function Created

<img src="./assets/02-lambda-function-created.webp" alt="Lambda Function Created" width="100%">

### 3. Configuring Test Event

<img src="./assets/03-configure-test-event.webp" alt="Configuring Test Event" width="100%">

### 4. Lambda Test Execution Result

<img src="./assets/04-test-execution-result.webp" alt="Lambda Test Execution Result" width="100%">

### 5. Creating the DEV Alias

<img src="./assets/05-create-alias-dev.webp" alt="Creating the DEV Alias" width="100%">

### 6. Lambda Function Overview

<img src="./assets/06-lambda-function-overview.webp" alt="Lambda Function Overview" width="100%">

### 7. Published Versions (Immutability)

<img src="./assets/07-published-versions.webp" alt="Published Versions (Immutability)" width="100%">

### 8. Creating the PROD Alias

<img src="./assets/08-create-alias-prod.webp" alt="Creating the PROD Alias" width="100%">

### 9. Aliases Index (PROD and DEV)

<img src="./assets/09-aliases-dev-prod.webp" alt="Aliases Index (PROD and DEV)" width="100%">

### 10. API Gateway Creation

<img src="./assets/10-create-api-gateway.webp" alt="API Gateway Creation" width="100%">

### 11. Selecting REST API Type

<img src="./assets/11-select-rest-api.webp" alt="Selecting REST API Type" width="100%">

### 12. Creating the /hello Resource

<img src="./assets/12-create-resource-hello.webp" alt="Creating the /hello Resource" width="100%">

### 13. GET Method Configuration with Lambda Integration (Stage Variable)

<img src="./assets/13-create-method-get-proxy.webp" alt="GET Method Configuration with Lambda Integration (Stage Variable)" width="100%">

### 14. Deployment to Development Stage

<img src="./assets/14-deploy-stage-desenvolvimento.webp" alt="Deployment to Development Stage" width="100%">

### 15. Integration Editing (Adding Permissions)

<img src="./assets/15-edit-integration-prod.webp" alt="Integration Editing (Adding Permissions)" width="100%">

### 16. Deployment to Production Stage

<img src="./assets/16-deploy-stage-producao.webp" alt="Deployment to Production Stage" width="100%">

### 17. Stages Overview

<img src="./assets/17-stages-overview.webp" alt="Stages Overview" width="100%">

### 18. Expanded Routes within Stages

<img src="./assets/18-stages-expanded-routes.webp" alt="Expanded Routes within Stages" width="100%">

### 19. Dynamic Routing Test: Development Endpoint

<img src="./assets/19-test-result-desenvolvimento.webp" alt="Dynamic Routing Test: Development Endpoint" width="100%">

### 20. Dynamic Routing Test: Production Endpoint

<img src="./assets/20-test-result-producao.webp" alt="Dynamic Routing Test: Production Endpoint" width="100%">

</details>

---

## 💡 Key Learnings

- **Versioning = Safety:** A published version never changes. This gives me the security that if something breaks in new code, I can revert the PROD Alias back to a known-good version in seconds.
- **Power of Stage Variables:** They prevent me from having to duplicate my entire API for testing environments. Routing is handled cleanly and programmatically.
- **Blue/Green Deployment:** This lab is the foundation of safe deployments. I can deploy Version 2, test it in the dev stage, and when ready, simply switch the PROD Alias from version 1 to 2.

---

## 💰 Cost Awareness & Cleanup

| Resource | Free Tier? | Estimated Cost |
|----------|-----------|----------------|
| AWS Lambda | ✅ 1 Million free requests/month | $0.00 |
| Amazon API Gateway | ✅ 1 Million calls/month (12 months) | $0.00 |
| **Estimated Total** | | **$0.00** |

**Teardown checklist:**

1. Delete the **Amazon API Gateway** REST API (removing `dev` and `prod` stages).
2. Delete the **AWS Lambda** function (with versions/aliases), IAM Role, and **CloudWatch Log Group**.

---

## 🔗 References

- [AWS Lambda Function Versions & Aliases](https://docs.aws.amazon.com/lambda/latest/dg/configuration-aliases.html)
- [Using API Gateway Stage Variables](https://docs.aws.amazon.com/apigateway/latest/developerguide/stage-variables.html)
- [Implementing Canary Deployments on AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/configuration-aliases.html#configuring-alias-routing)
- [Blog Walkthrough: Technical Deep Dive](https://labs.caiocesar.tec.br/post/api-gateway-stages-e-lambda-aliases-separando-ambientes-com-aws-serverless)

---

## 🏷️ Competencies Demonstrated

`AWS Lambda Aliases` `API Gateway Stages` `Stage Variables` `CI/CD Concepts` `Blue-Green Deployment` `Serverless` `🟡 Intermediate`

---

[← Back to Index](../../../README-en.md)
