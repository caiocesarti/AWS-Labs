<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 03 — FinOps Automation with Lambda and EventBridge (EC2 Auto-Shutdown)

![Domain](https://img.shields.io/badge/Domain-Serverless-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Advanced-EF4444?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%2B%20IaC-232F3E?style=flat-square)

## 🚀 Summary

Serverless **FinOps and Cost Governance** automation: an **AWS Lambda (Python/Boto3)** function scheduled by **Amazon EventBridge** to detect and stop idle **Amazon EC2** instances outside business hours, guarded by mandatory **tag filtering (`AutoShutdown=true`)**, safe `DRY_RUN` mode, and an ABAC IAM policy constrained by `aws:ResourceTag`.

---

## 💼 Real-World Use Case

- **Industry:** Cloud Governance / Enterprise FinOps
- **Problem:** In development and QA accounts, engineers frequently launch EC2 instances for short-lived tests and leave them running overnight or over weekends, causing avoidable compute spend.
- **Solution:** Schedule an **AWS Lambda** function via **Amazon EventBridge** scoped strictly to instances carrying `AutoShutdown=true`. By default, the script runs non-destructive `StopInstances` with a `DRY_RUN` safeguard (and opt-in `terminate`), cutting idle spend without risking critical workloads.

---

## 🎯 Learning Objectives

- Enforce **Least Privilege** with ABAC (Attribute-Based Access Control) using `aws:ResourceTag/AutoShutdown` IAM conditions.
- Build resilient multi-region **Python (Boto3)** automation using paginators, environment variables (`DRY_RUN`, `ACTION`, `TAG_KEY`), and structured logging.
- Schedule recurring serverless triggers with **Amazon EventBridge** cron expressions.
- Validate automated EC2 state transitions and inspect execution output in CloudWatch Logs.

---

## 🛠️ AWS Services Used

| Service | Role in Lab |
| --- | --- |
| **AWS Lambda** | Executes Python/Boto3 logic to discover and stop/terminate tagged EC2 instances. |
| **Amazon EventBridge** | Serverless cron/rate scheduler invoking the Lambda function periodically. |
| **AWS IAM** | Execution role with least-privilege permissions constrained by `aws:ResourceTag/AutoShutdown`. |
| **Amazon EC2** | Tagged target instances managed by the FinOps schedule. |

---

## 🏗️ Solution Architecture

<div align="center">
  <img src="./assets/architecture-lambda-eventbridge.drawio.webp" alt="FinOps automation architecture with Amazon EventBridge, AWS Lambda, IAM, and Amazon EC2" width="700">
</div>

---

## 🔒 Security & Well-Architected

- **Controls implemented in this lab:**
  - **IAM ABAC ([src/iam-policy.json](./src/iam-policy.json)):** `ec2:StopInstances` and `ec2:TerminateInstances` are restricted exclusively to instances carrying `aws:ResourceTag/AutoShutdown = true`, and CloudWatch Logs permissions are scoped to the function log group.
  - **Code guardrails ([src/lambda_function.py](./src/lambda_function.py)):** Safe defaults (`ACTION=stop`, `DRY_RUN=true`) prevent accidental termination during testing or misconfiguration.
  - **Infrastructure as Code:** Production-hardened Terraform version with SQS DLQ, KMS encryption, X-Ray tracing, and `reserved_concurrent_executions` in [iac/lambda-eventbridge-finops](../../../iac/lambda-eventbridge-finops/).
- **Production Hardening:**
  - Protect the `AutoShutdown` tag with an AWS Organizations **SCP** in production accounts to prevent unintended shutdowns.
  - Attach an **SQS Dead-Letter Queue (DLQ)** and CloudWatch Alarm on Lambda `Errors` for operational alerting.

---

## 🖥️ Lab Steps

### 1. ⚙️ Least-Privilege IAM Policy & Role (ABAC)

- **Action:** Created the custom IAM policy based on [src/iam-policy.json](./src/iam-policy.json) combining read-only EC2 discovery with tag-conditioned instance control (`AutoShutdown=true`).

### 2. 🛡️ Lambda Function Implementation

- **Action:** Deployed [src/lambda_function.py](./src/lambda_function.py) on Python 3.12/3.13 using Boto3 paginators, environment variables (`TARGET_REGIONS`, `TAG_KEY`, `TAG_VALUE`, `ACTION`, `DRY_RUN`), and a 60-second timeout for multi-region scans.

### 3. 🔍 EventBridge Schedule Configuration

- **Action:** Configured an **Amazon EventBridge** schedule rule (weeknight `cron` or `rate(1 minute)` during lab testing) targeting the Lambda function.

### 4. 🧰 Live Validation

- **Test:** Launched a test EC2 instance tagged `AutoShutdown=true`, verified candidate detection with `DRY_RUN=true` in CloudWatch Logs, then switched `DRY_RUN=false` to observe automated instance shutdown.

---

## 📸 Execution Evidence

<details>
<summary><b>📸 Expand all 18 execution screenshots</b></summary>

### 1. IAM Policies list

<img src="./assets/01-iam-policies-list.webp" alt="AWS IAM console listing custom policies" width="100%">

### 2. Custom IAM Policy JSON editor

<img src="./assets/02-policy-json-editor.webp" alt="IAM JSON editor defining least-privilege EC2 and CloudWatch permissions" width="100%">

### 3. IAM Policy created successfully

<img src="./assets/03-policy-created-success.webp" alt="Confirmation banner showing custom IAM policy creation" width="100%">

### 4. IAM Policy permission summary

<img src="./assets/04-policy-details.webp" alt="IAM policy details view showing scoped EC2 actions" width="100%">

### 5. IAM Roles list

<img src="./assets/05-iam-roles-list.webp" alt="AWS IAM Roles listing page" width="100%">

### 6. Configuring trusted entity (`lambda.amazonaws.com`)

<img src="./assets/06-create-role-trusted-entity.webp" alt="IAM Role creation selecting AWS Lambda as trusted service" width="100%">

### 7. Attaching the custom policy to the Role

<img src="./assets/07-create-role-add-permissions.webp" alt="Attaching custom EC2 automation policy to Lambda execution role" width="100%">

### 8. IAM Role creation review

<img src="./assets/08-create-role-review.webp" alt="Review screen prior to creating Lambda IAM execution role" width="100%">

### 9. Created IAM Role details

<img src="./assets/09-role-created-details.webp" alt="Created IAM Role summary page" width="100%">

### 10. Creating the AWS Lambda function

<img src="./assets/10-lambda-create-function.webp" alt="AWS Lambda console create function screen" width="100%">

### 11. Lambda runtime and execution role configuration

<img src="./assets/11-lambda-function-config.webp" alt="Lambda Python runtime and IAM execution role configuration" width="100%">

### 12. Provisioned Lambda function overview

<img src="./assets/12-lambda-function-created.webp" alt="Newly created AWS Lambda function dashboard" width="100%">

### 13. Increasing Lambda timeout for multi-region scans

<img src="./assets/13-lambda-edit-timeout.webp" alt="Editing Lambda timeout configuration for multi-region processing" width="100%">

### 14. Configuring Lambda handler entry point

<img src="./assets/14-lambda-edit-handler.webp" alt="Editing Lambda handler entry point configuration" width="100%">

### 15. Adding Amazon EventBridge trigger

<img src="./assets/15-eventbridge-add-trigger.webp" alt="Adding Amazon EventBridge scheduled trigger to Lambda" width="100%">

### 16. Configuring EventBridge schedule rule

<img src="./assets/16-eventbridge-rule-config.webp" alt="EventBridge rule schedule expression configuration" width="100%">

### 17. Lambda overview with active EventBridge trigger

<img src="./assets/17-lambda-overview-trigger-active.webp" alt="Lambda designer showing connected EventBridge trigger" width="100%">

### 18. Active EventBridge trigger details

<img src="./assets/18-lambda-trigger-details.webp" alt="Active EventBridge schedule trigger configuration details" width="100%">

</details>

> [!IMPORTANT]
> Account identifiers were masked on screenshots following security best practices.

---

## 💡 Key Learnings

- **ABAC dramatically shrinks blast radius:** Enforcing `aws:ResourceTag` conditions in IAM guarantees a code error cannot affect non-tagged production instances.
- **Safe-by-default automation:** Shipping with `DRY_RUN=true` and non-destructive `ACTION=stop` ensures operators verify target selection before enforcing state changes.
- **Serverless scheduling eliminates ops overhead:** EventBridge + Lambda replaces always-on cron servers or bastion hosts at zero idle cost.

---

## 💰 Cost Awareness & Cleanup

| Resource | Free Tier? | Estimated Cost |
| --- | --- | --- |
| AWS Lambda | ✅ 1M requests/mo (always free) | $0.00 |
| Amazon EventBridge | ✅ Covered under Free Tier | $0.00 |
| **Estimated Total** | | **$0.00** |

**Teardown checklist:**

1. Disable or delete the **Amazon EventBridge** schedule rule.
2. Delete the **AWS Lambda** function, its **CloudWatch Log Group**, and custom IAM Role/Policy.
3. Terminate any remaining test **EC2** instances.

---

## 🔗 References

- [Using AWS Lambda with Amazon EventBridge](https://docs.aws.amazon.com/lambda/latest/dg/services-cloudwatchevents.html)
- [Controlling Access to EC2 Resources Using Tags (ABAC)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/control-access-with-tags.html)
- [Terraform Reference Module: `iac/lambda-eventbridge-finops`](../../../iac/lambda-eventbridge-finops/)
- [Blog Walkthrough: Lambda & EventBridge EC2 Automation](https://labs.caiocesar.tec.br/post/automacao-com-lambda-e-eventbridge-terminador-de-ec2-na-aws)

---

## 🏷️ Competencies Demonstrated

`AWS Lambda` `Amazon EventBridge` `Cron Jobs` `FinOps` `Boto3` `IAM ABAC` `EC2 Automation` `🔴 Advanced`

---

[← Back to Index](../../../README-en.md)
