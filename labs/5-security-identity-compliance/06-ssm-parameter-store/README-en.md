<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 06 — AWS SSM Parameter Store and KMS: Secure Secrets Management

![Domain](https://img.shields.io/badge/Domain-Security%20%26%20Compliance-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Intermediate-F59E0B?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%2B%20IaC-232F3E?style=flat-square)

## 🚀 Summary

Securing Application Secrets and Configurations. In this lab, I isolated sensitive application configurations using the **AWS SSM Parameter Store** paired with the **AWS Key Management Service (KMS)**. I centralized the management of basic variables (like URLs) and established encrypted `SecureString` parameters for sensitive data (like passwords), ensuring that no secrets are exposed within the application's source code.

---

## 💼 Real-World Use Case

- **Industry:** Software Development and Data Engineering
- **Problem:** In a previous project, developers left database credentials hardcoded directly in the source. During a push to GitHub, these keys were leaked to a public repository, resulting in an unauthorized entry into the database.
- **Solution:** I wiped all passwords from the code. Now, I use the **SSM Parameter Store** as a central vault. The database password is stored as a `SecureString`, protected by AES-256 encryption via **AWS KMS**. When the application starts (on EC2 or Lambda), it calls the SSM API to retrieve the secret. If the code leaks on GitHub, an attacker sees only a path (e.g., `/app/prod/db_password`), but cannot access the actual value, which is protected by AWS identity layers.

---

## 🎯 Learning Objectives

- Create organized parameter hierarchies (e.g., `/app/dev` vs `/app/prod`).
- Store sensitive variables using **SecureString** types with KMS encryption.
- Differentiate between standard strings (free) and SecureStrings (secure).
- Manage parameter versions and use labels for change control.
- Administer **KMS Key Policies** to control who can decrypt sensitive data.
- Validate secret retrieval via **AWS CLI (CloudShell)** by testing decryption flags.

---

## 🛠️ AWS Services Used

| Service | Task Role |
|---------|-----------|
| **AWS SSM Parameter Store** | Central vault for application configurations and secrets. |
| **AWS KMS** | Cryptographic engine responsible for protecting SecureStrings. |
| **AWS CloudShell** | Command-line interface used to validate parameter access. |

---

## 🏗️ Solution Architecture

<div align="center">
  <img src="./assets/architecture-ssm-parameter-store.drawio.webp" alt="Solution Architecture" width="700">
</div>

---

## 🔒 Security & Well-Architected

- **Controls implemented in this lab:**
  - Secrets stored strictly as **AWS KMS-encrypted `SecureString`** parameters rather than plaintext in code or static configuration files.
  - On-demand retrieval via IAM roles with full CloudTrail visibility (`GetParameter` + `kms:Decrypt`).
- **Production Hardening:**
  - Use a dedicated auto-rotating **KMS CMK** with path-scoped IAM policies (`/app/prod/*`) and a `kms:ViaService` condition — see [iac/kms-ssm-secrets](../../../iac/kms-ssm-secrets/).
  - Use **AWS Secrets Manager** whenever native automated secret rotation (e.g., RDS credentials) is required.

---

## 🖥️ Lab Steps

### 1. ⚙️ Environment Configuration (Standard Strings)

- **Action:** I created parameters for database endpoints in different environments: `/my-app/dev/db_url` and `/my-app/prod/db_url`.
- **Results:** These are open strings in the console, ideal for non-sensitive URLs and metadata that still require centralization.

### 2. 🛡️ The Password Vault (KMS + SecureString)

- **Action:** I stored the actual password in the `/my-app/prod/db_password` parameter.
- **Implementation:** I selected the `SecureString` type and the default KMS key (`aws/ssm`). The password value became visually illegible in the AWS console, appearing only as asterisks or encrypted keys.

### 3. 🔍 CLI Validation (AWS CloudShell)

- **Action:** I executed terminal commands to simulate application behavior.
- **Test 1:** I attempted to read the parameter without the decryption flag. The result was an encrypted hash, proving the data is protected at rest.
- **Test 2:** I used the command `aws ssm get-parameter --name ... --with-decryption`. Since my user has KMS permissions, the system revealed the plaintext password, successfully validating the secure integration workflow.

---

## 📸 Execution Evidence

<details>
<summary><b>📸 Expand all 11 execution screenshots</b></summary>

### 1. Parameter Configuration: Defining environment variables for Dev and Prod

<img src="./assets/01-create-parameter-dev.webp" alt="Parameter Configuration: Defining environment variables for Dev and Prod" width="100%">
<img src="./assets/02-create-parameter-prod.webp" alt="Parameter Configuration: Defining environment variables for Dev and Prod" width="100%">
<img src="./assets/09-my-parameters.webp" alt="Parameter Configuration: Defining environment variables for Dev and Prod" width="100%">

---

### 2. Security and Organization: KMS setup and parameter labeling

<img src="./assets/03-configure-key.webp" alt="Security and Organization: KMS setup and parameter labeling" width="100%">
<img src="./assets/04-add-labels.webp" alt="Security and Organization: KMS setup and parameter labeling" width="100%">
<img src="./assets/05-key-policy.webp" alt="Security and Organization: KMS setup and parameter labeling" width="100%">
<img src="./assets/06-key-summary.webp" alt="Security and Organization: KMS setup and parameter labeling" width="100%">

---

### 3. Secrets Management: Storing passwords securely as SecureString

<img src="./assets/07-create-parameter-password-dev.webp" alt="Secrets Management: Storing passwords securely as SecureString" width="100%">
<img src="./assets/08-create-parameter-password-prod.webp" alt="Secrets Management: Storing passwords securely as SecureString" width="100%">

---

### 4. CLI Validation: Retrieving parameters via AWS CloudShell

<img src="./assets/10-cloudshell-without-decryption.webp" alt="CLI Validation: Retrieving parameters via AWS CloudShell" width="100%">
<img src="./assets/11-cloudshell-with-decryption.webp" alt="CLI Validation: Retrieving parameters via AWS CloudShell" width="100%">

</details>

---

## 💡 Key Learnings

- **Cost-Efficiency:** SSM Parameter Store (Standard tier) is free for up to 10,000 variables. It's a highly economical alternative to AWS Secrets Manager when automatic rotation features aren't required.
- **Multi-Layered Security:** I learned that even if someone has access to the SSM console, they cannot see the real password value without specific permissions in the KMS "Key Policy." This creates a double barrier of protection.
- **Goodbye Hardcoding:** Centralizing configurations allows me to update a password or URL once, and every EC2 instance or Lambda function receives the update on its next execution without redeploying code.

---

## 💰 Cost Awareness & Cleanup

| Resource | Free Tier? | Estimated Cost |
|----------|-----------|----------------|
| SSM Parameter Store | ✅ Free for Standard parameters | $0.00 |
| AWS KMS | ✅ AWS Managed keys for SSM are free | $0.00 |

**Teardown checklist:**

1. Delete test parameters in **AWS Systems Manager → Parameter Store**.
2. Schedule deletion for any custom **KMS CMK** created solely for the lab (7-day minimum wait; AWS-managed `aws/ssm` is free).

---

## 🔗 References

- [AWS Systems Manager Parameter Store](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-parameter-store.html)
- [Working with `SecureString` Parameters](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-paramstore-about.html#sysman-paramstore-securestring)
- [Terraform Reference Module: `iac/kms-ssm-secrets`](../../../iac/kms-ssm-secrets/)
- [Blog Walkthrough: Technical Deep Dive](https://labs.caiocesar.tec.br/post/aws-ssm-parameter-store-e-kms-gestao-segura-de-segredos-or-laboratorio-aws)

---

## 🏷️ Competencies Demonstrated

`AWS SSM Parameter Store` `KMS` `SecureString` `Secrets Management` `Application Security` `AWS CLI` `🟡 Intermediate`

---

[← Back to Index](../../../README-en.md)
