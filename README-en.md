<div align="center">
  <img src="./assets/banner.webp" alt="AWS Cloud Labs Portfolio Banner" width="100%" />

  <br />

  ![Labs](https://img.shields.io/badge/labs-35-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
  ![Domains](https://img.shields.io/badge/domains-7-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
  ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
  ![Terraform](https://img.shields.io/badge/Terraform-844FBA?style=flat-square&logo=terraform&logoColor=white)
  ![Bash](https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white)
  ![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)
  [![DevSecOps CI](https://img.shields.io/github/actions/workflow/status/caiocesarti/AWS-Labs/ci-security-quality.yml?branch=main&style=flat-square&logo=githubactions&logoColor=white&label=DevSecOps%20CI)](https://github.com/caiocesarti/AWS-Labs/actions/workflows/ci-security-quality.yml)
  [![CodeQL](https://img.shields.io/github/actions/workflow/status/caiocesarti/AWS-Labs/codeql.yml?branch=main&style=flat-square&logo=github&label=CodeQL)](https://github.com/caiocesarti/AWS-Labs/actions/workflows/codeql.yml)
  [![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/caiocesarti/AWS-Labs/badge?style=flat-square)](https://scorecard.dev/viewer/?uri=github.com/caiocesarti/AWS-Labs)

  <p>
    <a href="./README-en.md">🇺🇸 English</a> &nbsp;|&nbsp;
    <a href="./README.md">🇧🇷 Português</a>
  </p>
</div>

---

## About

Production-minded **AWS Cloud Engineering & DevSecOps Portfolio** featuring **35 hands-on labs** across **7 AWS domains**, standardized bilingual documentation (EN/PT), explicit **Security & Well-Architected** trade-offs, hardened reference scripts, **Terraform Infrastructure as Code** under [iac/](./iac/), and a strict **DevSecOps CI/CD** pipeline.

---

## Covered Domains

| Domain | Labs | Core Services & Technologies |
| --- | :---: | --- |
| ⚡ Serverless | 8 | Lambda, API Gateway, SNS, SQS, DLQ, EventBridge, Step Functions, WAF, Cognito |
| 🔒 Security & Compliance | 9 | IAM, STS, KMS, CloudWatch, CloudTrail, SSM, Athena, Config, Incident Response |
| 🌐 Network & Delivery | 4 | VPC, CloudFront, API Gateway, VPC Lattice, ALB, ECS, WAF |
| 📦 Storage | 4 | S3, EBS, Bucket Policy, Lifecycle, Pre-signed URLs, DLM |
| 🗄️ Database | 3 | DynamoDB, LSI, GSI, Boto3, Serverless CRUD |
| 🖥️ Compute | 4 | EC2, CloudShell, Elastic Beanstalk, Auto Scaling, ALB, IMDSv2 |
| 🤖 Generative AI | 3 | Amazon Bedrock, Prompt Management, Amazon Quick, Spaces, Chat Agents, Flows |

---

## Lab Catalog

<details>
<summary><b>⚡ Serverless</b> (8 Labs)</summary>
<br>

- **01. [Introduction to AWS Lambda](./labs/6-serverless/01-lambda-introduction/)** | `🔴 Advanced`
  > Event-driven image thumbnail processing with S3 triggers and safe `/tmp` isolation

- **02. [Lambda Aliases + API Gateway](./labs/6-serverless/02-lambda-api-gateway/)** | `🟡 Intermediate`
  > `dev`/`prod` stage isolation with immutable Lambda versions, aliases, and Stage Variables

- **03. [FinOps Automation: Lambda + EventBridge](./labs/6-serverless/03-lambda-eventbridge/)** | `🔴 Advanced`
  > Tag-scoped EC2 auto-shutdown (`AutoShutdown=true`), `DRY_RUN` safeguard, and IAM ABAC

- **04. [Full-Stack Serverless: Lambda + S3 + API Gateway](./labs/6-serverless/04-lambda-s3-game/)** | `🟡 Intermediate`
  > End-to-end serverless web app with hardened Python backend and S3 static frontend

- **05. [Resilient Messaging: SNS + SQS + DLQ](./labs/6-serverless/05-sns-sqs-dlq/)** | `🟡 Intermediate`
  > Asynchronous Pub/Sub with Dead-Letter Queue isolation and Confused-Deputy-safe policies

- **06. [Fan-Out Architecture: SNS → SQS + Lambda](./labs/6-serverless/06-sns-sqs-fanout/)** | `🔴 Advanced`
  > Decoupled fan-out topology with attribute-based SNS message filtering (`EventType`, `TransactionValue`)

- **07. [S3 Event Notifications with SNS and SQS](./labs/6-serverless/07-s3-sns-sqs-events/)** | `🔴 Advanced`
  > Native bucket-event auditing with `2012-10-17` policies and `aws:SourceAccount` guards

- **08. [AWS Serverless Demonstrated (Exam Lab)](./labs/6-serverless/08-aws-serverless-demonstrated/)** | `🔴 Advanced`
  > Practical exam lab: serverless e-commerce with Step Functions, Cognito, WAF, VPC, and CodePipeline

</details>

<details>
<summary><b>🔒 Security, Identity, and Compliance</b> (9 Labs)</summary>
<br>

- **01. [Introduction to AWS IAM](./labs/5-security-identity-compliance/01-iam-introduction/)** | `🟢 Foundational`
  > User lifecycle, RBAC IAM groups, and least-privilege access policies

- **02. [AWS STS: Temporary Credentials](./labs/5-security-identity-compliance/02-aws-sts/)** | `🟢 Foundational`
  > Programmatic `AssumeRole` emitting short-lived environment credentials without static keys

- **03. [IAM: Restricted S3 Access (ReadOnly)](./labs/5-security-identity-compliance/03-iam-s3-readonly/)** | `🟢 Foundational`
  > Hands-on least-privilege enforcement and negative access verification via Managed Groups

- **04. [FinOps: Cost Governance with AWS Budgets](./labs/5-security-identity-compliance/04-aws-budgets/)** | `🟢 Foundational`
  > Proactive actual and forecasted spend tracking with threshold alerts

- **05. [Observability & Auditing: CloudWatch + CloudTrail](./labs/5-security-identity-compliance/05-cloudwatch-cloudtrail/)** | `🟡 Intermediate`
  > EC2 load monitoring with SNS alarms paired with immutable API-call auditing

- **06. [Secrets Management: SSM Parameter Store + KMS](./labs/5-security-identity-compliance/06-ssm-parameter-store/)** | `🟡 Intermediate`
  > Managing AWS KMS-encrypted `SecureString` parameters securely at runtime

- **07. [Basic AWS Environment Security Audit](./labs/5-security-identity-compliance/07-aws-basic-audit/)** | `🟡 Intermediate`
  > Posture review across IAM identities, VPC Security Groups, and CloudTrail/S3 audit trails

- **08. [AWS KMS: Cryptographic Key Management](./labs/5-security-identity-compliance/08-aws-kms-introduction/)** | `🟡 Intermediate`
  > Symmetric CMK lifecycle, explicit Key Policies, S3 SSE-KMS, and CloudTrail auditing

- **09. [AWS Incident Response Demonstrated (Exam Lab)](./labs/5-security-identity-compliance/09-aws-incident-response-demonstrated/)** | `🔴 Advanced`
  > Practical exam lab: CloudTrail + Athena forensics, NACL containment, IMDSv2, SSM, and AWS Config

</details>

<details>
<summary><b>🌐 Network and Content Delivery</b> (4 Labs)</summary>
<br>

- **01. [Introduction to Amazon VPC](./labs/4-network-and-content-delivery/01-vpc-introduction/)** | `🟢 Foundational`
  > Multi-AZ public/private subnets, NAT Gateway, Internet Gateway, and Route Tables

- **02. [Introduction to Amazon CloudFront](./labs/4-network-and-content-delivery/02-cloudfront-introduction/)** | `🟢 Foundational`
  > Global content delivery (CDN) via Edge Locations backed by Amazon S3

- **03. [Introduction to Amazon API Gateway](./labs/4-network-and-content-delivery/03-api-gateway-introduction/)** | `🟢 Foundational`
  > Serverless REST microservice integrating API Gateway with Node.js ESM Lambda and CloudWatch Logs

- **04. [AWS Application Networking Demonstrated (Exam Lab)](./labs/4-network-and-content-delivery/04-aws-application-networking-demonstrated/)** | `🔴 Advanced`
  > Practical exam lab: L7 service mesh with VPC Lattice, ECS, ALB, API Gateway, WAF, and CloudFront

</details>

<details>
<summary><b>📦 Storage</b> (4 Labs)</summary>
<br>

- **01. [Amazon S3: Bucket Policies and Versioning](./labs/2-storage/01-s3-introduction/)** | `🟡 Intermediate`
  > TLS-only Bucket Policies, Block Public Access (BPA), SSM CLI validation, and version recovery

- **02. [Amazon S3: Lifecycle and Server Access Logging](./labs/2-storage/02-s3-advanced-management/)** | `🟢 Foundational`
  > FinOps tiering (Standard → IA → Glacier), segregated audit logging, and Pre-signed URLs

- **03. [Amazon S3: BPA, Version Recovery, and Pre-signed URLs (60s)](./labs/2-storage/03-s3-basic-advanced/)** | `🟢 Foundational`
  > Perimeter lockdown, overwrite recovery testing, and live HTTP 200 → 403 expiration verification

- **04. [Amazon EBS: `gp3` Volumes, Linux Mounting, and DLM](./labs/2-storage/04-ebs-mount-snapshots/)** | `🟡 Intermediate`
  > Stateful data separation with `ext4`, UUID `/etc/fstab` persistence, and automated DLM snapshots

</details>

<details>
<summary><b>🗄️ Database</b> (3 Labs)</summary>
<br>

- **01. [Introduction to Amazon DynamoDB](./labs/3-database/01-amazon-dynamodb-introduction/)** | `🟢 Foundational`
  > NoSQL Partition Key/Sort Key modeling and Query vs. Scan evaluation

- **02. [DynamoDB Serverless CRUD: API Gateway + Lambda](./labs/3-database/02-dynamodb-lambda-crud/)** | `🟡 Intermediate`
  > Python/Boto3 REST API with conditional writes, pagination, and XSS-safe frontend

- **03. [DynamoDB: Local Secondary Indexes (LSI) & Global Secondary Indexes (GSI)](./labs/3-database/03-dynamodb-lsi-gsi/)** | `🟡 Intermediate`
  > Access-pattern tuning (11.54% Scan → 100% Query efficiency) and CloudShell batch loading

</details>

<details>
<summary><b>🖥️ Compute</b> (4 Labs)</summary>
<br>

- **01. [Introduction to Amazon EC2](./labs/1-compute/01-ec2-introduction/)** | `🟢 Foundational`
  > Full lifecycle: User Data, Termination Protection, out-of-band diagnostics, and vertical resize

- **02. [Amazon EC2 via Console & AWS CloudShell](./labs/1-compute/02-ec2-console-cloudshell/)** | `🟢 Foundational`
  > Automated AWS CLI provisioning with SSM dynamic AMI resolution, IMDSv2, and encrypted EBS

- **03. [AWS Elastic Beanstalk (PaaS)](./labs/1-compute/03-elastic-beanstalk/)** | `🟢 Foundational`
  > Managed web deployment with IAM Service Role and Instance Profile separation

- **04. [EC2 Auto Scaling + Application Load Balancer (ALB)](./labs/1-compute/04-auto-scaling-alb/)** | `🟡 Intermediate`
  > Multi-AZ high availability with versioned Launch Template, IMDSv2, ASG, and ALB Health Checks

</details>

<details>
<summary><b>🤖 Generative AI</b> (3 Labs)</summary>
<br>

- **01. [HR Agent with Amazon Quick](./labs/7-generative-ai/01-quicksight-hr-agent/)** | `🟢 Foundational`
  > Spaces, Chat Agents, Agent Builder, and two-layer RBAC governance for HR teams

- **02. [Researching and Creating Flows with Amazon Quick](./labs/7-generative-ai/02-quicksight-flows/)** | `🟡 Intermediate`
  > Quick Research, workflow automation with Flows, and OpenAPI connectors for onboarding

- **03. [Exploring Amazon Bedrock Playgrounds](./labs/7-generative-ai/03-amazon-bedrock-playgrounds/)** | `🟢 Foundational`
  > Side-by-side LLM evaluation (Compare Mode), hyperparameter tuning, and versioned Prompt Management

</details>

---

## Infrastructure as Code (`/iac`)

Production-hardened **Terraform** reference modules continuously validated in CI (`terraform validate`, `TFLint`, `Trivy`, and `Checkov`):

| Module | Description |
| --- | --- |
| [`iac/vpc-multi-az`](./iac/vpc-multi-az/) | Multi-AZ VPC, restricted Default SG, NAT Gateway, S3 Gateway Endpoint, and KMS VPC Flow Logs |
| [`iac/s3-secure-governance`](./iac/s3-secure-governance/) | Full BPA S3, Versioning, KMS CMK encryption, segregated Access Logs, TLS-only, FinOps Lifecycle |
| [`iac/lambda-eventbridge-finops`](./iac/lambda-eventbridge-finops/) | Tag-scoped EC2 Auto-Shutdown (`AutoShutdown=true`), `DRY_RUN`, KMS SQS DLQ, X-Ray, IAM ABAC |
| [`iac/kms-ssm-secrets`](./iac/kms-ssm-secrets/) | Auto-rotating KMS CMK + encrypted SSM `SecureString` + least-privilege `kms:ViaService` IAM Policy |

See full documentation in [iac/README-en.md](./iac/README-en.md).

---

## DevSecOps & Governance Practices

Every PR and commit is verified against automated engineering gates:

- **Supply-Chain Hardening:** 100% of GitHub Actions pinned to **full 40-char commit SHAs**, top-level `permissions: {}`, `persist-credentials: false`, `step-security/harden-runner`, `actionlint`, `zizmor`, weekly **Dependabot**, and **OpenSSF Scorecard**.
- **Secrets & SAST:** GitHub Secret Scanning + Push Protection, **Gitleaks**, **AWS Leak Guard**, **CodeQL** (Python, JavaScript, Actions), **Ruff**, **Bandit (SARIF)**, and **ShellCheck**.
- **IaC Security:** `terraform fmt/validate`, **TFLint**, **Trivy Config (SARIF)**, and **Checkov (SARIF)**.
- **Documentation Governance:** [scripts/validate_repo.py](./scripts/validate_repo.py) deterministically enforces PT/EN parity, canonical section structure, image `alt` accessibility, `.webp` assets (≤ 500 KB), zero orphan files, `markdownlint-cli2`, and **Lychee** link verification.

---

## Repository Structure

```text
AWS-Labs/
├── .github/                  # DevSecOps workflows, Dependabot, CODEOWNERS, Templates
├── assets/                   # Optimized banner (.webp) and OpenGraph Social Preview
├── iac/                      # CI-validated, hardened Terraform modules
├── labs/<domain>/<nn-lab>/   # 35 labs (README.md, README-en.md, src/, assets/)
├── scripts/                  # Deterministic governance validator (validate_repo.py)
├── CHANGELOG.md              # SemVer history (Keep a Changelog)
└── SECURITY.md               # Security policy and private vulnerability reporting
```

---

## Author

**Caio Cesar** — Cloud & DevSecOps Engineer · IT Graduate · AWS re/Start Graduate  
**AWS Certifications:** `CLF-C02` · `DVA-C02` · `SAA-C03` · `AIF-C01`

[![LinkedIn](https://img.shields.io/badge/LinkedIn-caiocesardev-0A66C2?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/caiocesardev/)
[![GitHub](https://img.shields.io/badge/GitHub-caiocesarti-181717?style=flat-square&logo=github)](https://github.com/caiocesarti)
[![Blog](https://img.shields.io/badge/Blog-labs.caiocesar.tec.br-FF9900?style=flat-square&logo=amazonaws&logoColor=white)](https://labs.caiocesar.tec.br)
