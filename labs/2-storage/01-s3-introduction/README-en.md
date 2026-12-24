<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 01 — Introduction to Amazon S3: Bucket Policies and Versioning

![Domain](https://img.shields.io/badge/Domain-Storage-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Intermediate-F59E0B?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%2B%20Policy-232F3E?style=flat-square)

## 🚀 Summary

Deployment of granular access controls and data-resilience safeguards on **Amazon S3**. This lab configures least-privilege **JSON Bucket Policies**, validates **Block Public Access (BPA)** precedence, tests role-based object access from an **EC2** instance via **AWS Systems Manager (SSM)**, and demonstrates point-in-time recovery using **Object Versioning**.

---

## 💼 Real-World Use Case

- **Industry:** Healthcare / Financial Services
- **Problem:** Backend services write sensitive PDF reports to S3 buckets. Misconfigured bucket policies frequently lead to accidental public data exposure, while faulty automation scripts can overwrite or delete business-critical files.
- **Solution:** Combine **Block Public Access (BPA)** with a least-privilege JSON **Bucket Policy** that authorizes reads/writes exclusively from an internal IAM Instance Profile Role, and enable **Object Versioning** so deletions create reversible *Delete Markers* rather than immediately erasing data.

---

## 🎯 Learning Objectives

- Enforce **Block Public Access (BPA)** and verify its precedence over bucket ACLs and policies.
- Author and attach a least-privilege JSON **Bucket Policy** scoping `s3:GetObject` and `s3:PutObject` to a specific IAM Role ARN.
- Validate bucket access over **AWS Systems Manager (SSM) Session Manager** and **AWS CLI** without static IAM access keys or open SSH ports.
- Enable **Object Versioning** and test recovery from *Delete Markers* versus permanent deletion by `Version ID`.

---

## 🛠️ AWS Services Used

| Service | Role in Lab |
| --- | --- |
| **Amazon S3** | Private object store protected by BPA, Bucket Policies, and Object Versioning. |
| **Amazon EC2** | Client workload testing programmatic read/write operations via AWS CLI. |
| **AWS Systems Manager** | Secure shell access (Session Manager) replacing direct SSH access. |
| **AWS IAM** | Instance Profile Role providing short-lived credentials without static access keys. |

---

## 🏗️ Solution Architecture

<div align="center">
  <img src="./assets/architecture-s3-introduction.drawio.webp" alt="Amazon S3 access control architecture with EC2 Instance Profile, Bucket Policy, and Versioning" width="700">
</div>

---

## 🔒 Security & Well-Architected

- **Controls implemented in this lab:**
  - [src/bucket-policy.json](./src/bucket-policy.json) enforces **TLS-only transport** (`Deny` when `aws:SecureTransport: false`) alongside role-scoped access.
  - Access from EC2 uses an **IAM Instance Profile** (short-lived STS credentials) and **SSM Session Manager** (zero exposed SSH ports).
  - **Object Versioning** protects against accidental overwrites and destructive script bugs.
- **Production Hardening:**
  - Enable **Account-level Block Public Access** and **BucketOwnerEnforced** (ACLs disabled).
  - Enforce **SSE-KMS (CMK)** with **S3 Bucket Keys**, add **S3 Gateway VPC Endpoint** for private routing without NAT charges, and audit sensitive reads with **CloudTrail Data Events** — see [iac/s3-secure-governance](../../../iac/s3-secure-governance/).

---

## 🖥️ Lab Steps

### 1. 📦 Private Bucket Setup

- **Action:** Provisioned `reportbucket-<id>` and uploaded [src/sample-file.txt](./src/sample-file.txt) to establish a baseline private object.

### 2. 🛡️ Block Public Access (BPA) Verification

- **Action:** Verified how **Block Public Access** overrides legacy ACLs and public policy statements by default.

### 3. 📝 Least-Privilege Bucket Policy

- **Action:** Authored [src/bucket-policy.json](./src/bucket-policy.json) granting `s3:GetObject` and `s3:PutObject` exclusively to the EC2 Instance Profile Role while denying non-TLS traffic (`aws:SecureTransport: false`).

### 4. 💻 End-to-End Validation via SSM & AWS CLI

- **Action:** Connected to the EC2 instance via **SSM Session Manager** and ran `aws s3 ls` and `aws s3 cp` to verify authorized role access, while confirming unauthenticated HTTP requests receive `AccessDenied`.

### 5. ⏱️ Object Versioning & Recovery

- **Action:** Enabled **Object Versioning**, deleted the test object to observe the injected *Delete Marker*, restored visibility by removing the marker, and finally performed a permanent deletion targeting the explicit `Version ID`.

---

## 📸 Execution Evidence

<details>
<summary><b>📸 Expand all 12 execution screenshots</b></summary>

### 1. SSM Session Manager access verifying AWS CLI connectivity without SSH

<img src="./assets/Systems-Manager-Access.webp" alt="SSM Session Manager terminal verifying EC2 access to S3 via AWS CLI" width="100%">

### 2. Initial test object uploaded to the S3 bucket

<img src="./assets/reportbucket-sample-file-txt.webp" alt="Amazon S3 console displaying sample-file.txt uploaded to the bucket" width="100%">

### 3. AWS Policy Generator configured for S3 bucket permissions

<img src="./assets/AWS-Policy-Generator-s3.webp" alt="AWS Policy Generator interface building S3 bucket policy statements" width="100%">

### 4. Generated JSON policy document scoped to target ARNs

<img src="./assets/AWS-Policy-Generator-s3-json.webp" alt="Generated JSON S3 bucket policy document scoped to target ARNs" width="100%">

### 5. Updating the Bucket Policy in the Amazon S3 console

<img src="./assets/S3-bucket-S3-policy-update.webp" alt="Amazon S3 console bucket policy editor during policy update" width="100%">

### 6. Confirmation of applied Bucket Policy

<img src="./assets/policy-edit-bucket-S3.webp" alt="Amazon S3 console confirming the updated bucket policy is active" width="100%">

### 7. Enabling Object Versioning on the bucket

<img src="./assets/S3-bucket-S3-versioning.webp" alt="Amazon S3 console enabling Bucket Versioning" width="100%">

### 8. Versioned object properties and metadata

<img src="./assets/S3-bucket-S3-version-sample-file.webp" alt="Amazon S3 object details displaying assigned Version ID and metadata" width="100%">

### 9. Historical version listing for `sample-file.txt`

<img src="./assets/sample-file-txt-Object-in-S3-bucket-versions.webp" alt="List of historical versions associated with sample-file.txt in S3" width="100%">

### 10. Deleting the object to trigger a Delete Marker

<img src="./assets/Delete-objects-S3-bucket.webp" alt="Amazon S3 delete confirmation screen demonstrating logical deletion" width="100%">

### 11. Delete Marker preserving the underlying object version

<img src="./assets/-S3-bucket-S3-Delete-Marker.webp" alt="Amazon S3 console displaying Delete Marker preserving prior object version" width="100%">

### 12. Permanent deletion targeting the explicit Version ID

<img src="./assets/S3-bucket-permanently-delete.webp" alt="Amazon S3 permanent deletion screen targeting specific object Version ID" width="100%">

</details>

> [!IMPORTANT]
> Account and bucket identifiers were masked following public repository security best practices.

---

## 💡 Key Learnings

- **Block Public Access precedence:** BPA acts as an account- and bucket-level guardrail that overrides permissive ACLs or policies.
- **Reversible deletions via Versioning:** Standard `DeleteObject` calls on versioned buckets insert *Delete Markers* rather than destroying data, providing fast recovery against operational mistakes.
- **Role-based authentication eliminates static keys:** Granting S3 access to an EC2 Instance Profile Role avoids storing long-lived IAM access keys on disk.

---

## 💰 Cost Awareness & Cleanup

| Resource | Free Tier? | Estimated Cost |
| --- | --- | --- |
| S3 Standard | ✅ 5 GB / 2,000 PUTs / 20,000 GETs | $0.00 |
| EC2 (`t3.micro`) | ✅ 750h/mo (12 months) | $0.00 |
| **Estimated Total** | | **$0.00** |

**Teardown checklist:**

1. Empty all object versions and *Delete Markers* in the S3 bucket (`Empty bucket`), then delete the bucket.
2. Terminate the test EC2 instance and delete the lab IAM Role/Instance Profile.

---

## 🔗 References

- [Bucket Policies and User Policies — Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-iam-policies.html)
- [Blocking Public Access to Your Amazon S3 Storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html)
- [Using Versioning in S3 Buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html)
- [Terraform Reference Module: `iac/s3-secure-governance`](../../../iac/s3-secure-governance/)

---

## 🏷️ Competencies Demonstrated

`S3` `Bucket Policies` `Block Public Access` `Versioning` `IAM Roles` `AWS CLI` `Systems Manager` `🟡 Intermediate`

---

[← Back to Index](../../../README-en.md)
