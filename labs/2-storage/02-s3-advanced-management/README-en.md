<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 02 — Advanced Amazon S3 Management: Lifecycle and Server Access Logging

![Domain](https://img.shields.io/badge/Domain-Storage-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Foundational-22C55E?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On-232F3E?style=flat-square)

## 🚀 Summary

Implementation of data governance, FinOps tiering, and access auditing on **Amazon S3**. This lab configures automated **S3 Lifecycle Rules** (Standard → Standard-IA → Glacier → Expiration), enables **Object Versioning**, establishes a segregated audit trail via **Server Access Logging**, and demonstrates time-bound sharing using **Pre-signed URLs** through the AWS CLI.

---

## 💼 Real-World Use Case

- **Industry:** Healthcare / Legal (Compliance & Auditing)
- **Problem:** A legal firm accumulates hundreds of terabytes of case documents in Amazon S3. Keeping rarely accessed historical files in *S3 Standard* inflates storage costs, and the organization lacks a segregated audit trail of `GetObject`/`PutObject` requests for compliance reviews.
- **Solution:** Enforce **S3 Lifecycle Rules** to automatically transition aging objects to lower-cost tiers (*Standard-IA* and *Glacier Flexible Retrieval*) with scheduled expiration, enable **Server Access Logging** targeting a dedicated audit bucket, and issue short-lived **Pre-signed URLs** instead of provisioning static IAM users for external auditors.

---

## 🎯 Learning Objectives

- Enable **Object Versioning** to safeguard against accidental overwrites and deletions.
- Configure **S3 Lifecycle Rules** applying FinOps tier transitions (*Standard-IA*, *Glacier*) and scheduled expiration.
- Enable **Server Access Logging** using a dedicated destination bucket for audit separation.
- Generate short-lived **Pre-signed URLs** via the AWS CLI (300-second TTL) for controlled access to private objects.

---

## 🛠️ AWS Services Used

| Service | Role in Lab |
| --- | --- |
| **Amazon S3** | Versioned object storage with separation between primary data and audit log buckets. |
| **S3 Lifecycle** | Automated orchestration of storage class transitions and object/version expiration. |
| **S3 Server Access Logging** | Detailed request logging for security auditing and downstream SIEM ingestion. |
| **AWS CLI** | Programmatic generation of SigV4-signed Pre-signed URLs with explicit expiration. |

---

## 🏗️ Solution Architecture

<div align="center">
  <img src="./assets/architecture-s3-advanced-management.webp" alt="S3 governance architecture with Versioning, Lifecycle, Server Access Logging, and Pre-signed URLs" width="700">
</div>

---

## 🔒 Security & Well-Architected

- **Controls implemented in this lab:**
  - Bucket segregation: access logs are written to a dedicated target bucket, preventing infinite logging loops and isolating audit records.
  - Pre-signed URLs eliminate the need for public bucket policies or long-lived IAM credentials for temporary external access.
  - Lifecycle rules optimize cold-data costs while bounding storage growth.
- **Production Hardening:**
  - Enforce **SSE-KMS (CMK)** with **S3 Bucket Keys**, account-level **Block Public Access**, and a Bucket Policy denying `aws:SecureTransport: false` (TLS-only).
  - Add `AbortIncompleteMultipartUpload` (7 days) and noncurrent-version expiration rules to Lifecycle policies.
  - Combine with **S3 Object Lock** (WORM) and **CloudTrail Data Events** for regulated workloads — see the reference module in [iac/s3-secure-governance](../../../iac/s3-secure-governance/).

---

## 🖥️ Lab Steps

### 1. 🛡️ Bucket Provisioning and Versioning

- **Action:** Created two segregated buckets: a primary data bucket and a dedicated access-logs bucket.
- **Configuration:** Enabled **Bucket Versioning** on the primary bucket and verified that standard deletions insert *Delete Markers* while preserving historical versions of [src/Lab9.txt](./src/Lab9.txt).

### 2. 📉 Automated FinOps with Lifecycle Rules

- **Action:** Defined an end-to-end storage retention policy:
  - **Day 30:** Transition objects to *S3 Standard-IA* (Infrequent Access).
  - **Day 90:** Transition objects to *S3 Glacier Flexible Retrieval*.
  - **Day 365:** Expire and permanently delete objects at the end of the retention window.

### 3. ⏱️ Time-Bound Sharing via Pre-signed URL

- **Action:** Generated a 5-minute signed URL via the AWS CLI:
  - `aws s3 presign s3://<bucket-name>/Lab9.txt --expires-in 300`
- **Validation:** The URL served the object within the 300-second window and returned `AccessDenied` immediately after expiration.

### 4. 🕵️ Auditing with Server Access Logging

- **Action:** Enabled **Server Access Logging** on the primary bucket targeting the segregated log bucket under a dedicated prefix (`logs/`), establishing a clean audit trail ready for SIEM ingestion.

---

## 📸 Execution Evidence

### 1. Created buckets separating primary data and audit logs

<img src="./assets/01-s3-buckets-list.webp" alt="Amazon S3 bucket list showing separation between data bucket and audit log bucket" width="100%">

### 2. Object Versioning enabled on the primary bucket

<img src="./assets/02-s3-versioning-active.webp" alt="Amazon S3 console confirming Bucket Versioning is enabled" width="100%">

### 3. Lifecycle rules configured for Standard-IA and Glacier transitions

<img src="./assets/03-s3-lifecycle-rules.webp" alt="S3 Lifecycle Rules configuration transitioning objects to Standard-IA and Glacier" width="100%">

### 4. Server Access Logging delivering logs to the dedicated audit bucket

<img src="./assets/04-s3-server-logging-config.webp" alt="Server Access Logging configuration targeting the segregated audit bucket" width="100%">

> [!IMPORTANT]
> Account identifiers and real bucket names were masked following security best practices.

---

## 💡 Key Learnings

- **Versioning requires complementary Lifecycle rules:** Object Versioning protects against accidental deletion via *Delete Markers*, but noncurrent versions continue accruing charges unless explicitly expired.
- **Log bucket segregation prevents cost loops:** Writing Server Access Logs into the same source bucket triggers recursive log generation; always target a separate bucket.
- **Pre-signed URLs shrink the IAM blast radius:** Issuing short-lived SigV4 URLs avoids creating static external IAM users or relaxing bucket permissions.

---

## 💰 Cost Awareness & Cleanup

| Resource | Free Tier? | Estimated Cost |
| --- | --- | --- |
| S3 Standard | ✅ 5 GB / 2,000 PUTs / 20,000 GETs | $0.00 |
| S3 Glacier / Lifecycle | Billed only after transitions (30–90 days) | $0.00 |
| **Estimated Total** | | **$0.00** |

**Teardown checklist:**

1. Disable **Server Access Logging** on the primary bucket before emptying the log bucket.
2. Delete all object versions and *Delete Markers* in both buckets (`Empty bucket`).
3. Delete both the primary data bucket and the access-logs bucket.

---

## 🔗 References

- [Managing Your Storage Lifecycle — Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html)
- [Logging Requests Using Server Access Logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html)
- [Sharing Objects with Presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ShareObjectPreSignedURL.html)
- [Terraform Reference Module: `iac/s3-secure-governance`](../../../iac/s3-secure-governance/)

---

## 🏷️ Competencies Demonstrated

`S3` `Versioning` `Lifecycle Rules` `Pre-signed URLs` `Server Access Logging` `FinOps` `Glacier` `🟢 Foundational`

---

[← Back to Index](../../../README-en.md)
