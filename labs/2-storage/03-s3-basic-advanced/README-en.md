<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 03 — Amazon S3: Block Public Access, Version Recovery, and Pre-signed URLs (60s TTL)

![Domain](https://img.shields.io/badge/Domain-Storage-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Foundational-22C55E?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On-232F3E?style=flat-square)

## 🚀 Summary

While Lab 02 focuses on long-term governance (*Lifecycle* and *Server Access Logging*), this lab focuses on **perimeter lockdown and strict expiration testing** in Amazon S3: enforcing **Block Public Access (BPA)**, validating overwrite recovery with **Object Versioning**, and verifying end-to-end cryptographic expiration (HTTP `200` → HTTP `403 AccessDenied`) of a **Pre-signed URL** with a 60-second TTL.

---

## 💼 Real-World Use Case

- **Industry:** Tax Advisory / External Auditing
- **Problem:** Finance teams must share confidential tax receipts with external auditors without opening bucket ACLs/policies or sending large attachments over email (which violates DLP controls). Frequent document updates also introduce risk of accidental overwrite.
- **Solution:** Keep the bucket strictly private with **Block Public Access**, enable **Object Versioning** to preserve previous versions, and issue a 60-second **Pre-signed URL** (`ExpiresIn: 60`) so the object transfers over the AWS backbone and access expires automatically.

---

## 🎯 Learning Objectives

- Provision a private Amazon S3 bucket enforcing all **Block Public Access (BPA)** settings.
- Test object overwrites (`Version 1` vs `Version 2`) and validate point-in-time recovery using **Object Versioning**.
- Configure an automated Lifecycle transition to **S3 Glacier Instant Retrieval** after 30 days.
- Verify HTTP `200` (active) and HTTP `403 AccessDenied` (expired) behavior on a 60-second **Pre-signed URL**.

---

## 🛠️ AWS Services Used

| Service | Role in Lab |
| --- | --- |
| **Amazon S3** | Private object repository protected by Block Public Access, Versioning, and Glacier Instant Retrieval transitions. |
| **S3 Pre-signed URLs** | SigV4-based temporary delegation mechanism eliminating static external IAM credentials. |

---

## 🏗️ Solution Architecture

<div align="center">
  <img src="./assets/architecture-s3-basic-advanced.webp" alt="S3 architecture with Block Public Access, Object Versioning, and 60-second Pre-signed URLs" width="700">
</div>

---

## 🔒 Security & Well-Architected

- **Controls implemented in this lab:**
  - **Block Public Access** prevents accidental public exposure even if permissive ACLs or policies are later attached.
  - 60-second **Pre-signed URLs** apply just-in-time, least-privilege access without permanent external accounts.
  - **Object Versioning** protects against accidental overwrites and deletions.
- **Production Hardening:**
  - Generate Pre-signed URLs from a minimally scoped **IAM Role (STS)** (`s3:GetObject` on the exact prefix) — note that URLs expire early if the signing STS session expires first.
  - Enforce **SSE-KMS**, require **TLS** (`aws:SecureTransport`), and audit sensitive reads with **CloudTrail Data Events**.

---

## 🖥️ Lab Steps

### 1. 🛡️ Private Bucket Provisioning (Block Public Access)

- **Action:** Created a private S3 bucket in `us-east-1` with all four **Block Public Access** safeguards enabled.

### 2. 🗄️ Overwrite and Versioning Validation

- **Action:** Enabled **Object Versioning** and uploaded successive revisions of [src/Lab3.txt](./src/Lab3.txt) (*Version 1* and *Version 2*).
- **Validation:** S3 retained both versions under distinct `Version ID`s, allowing immediate rollback without data loss.

### 3. 📉 Glacier Instant Retrieval Lifecycle Rule

- **Action:** Configured the Lifecycle rule `MoveToGlacierAfter30Days` to transition idle objects to *Glacier Instant Retrieval* after 30 days.

### 4. 🔗 Pre-signed URL Expiration Test (60s TTL)

- **Action:** Generated a Pre-signed URL valid for `60` seconds for the private test object.
- **Validation:** In an incognito browser session, the initial request returned **HTTP 200**; reloading after 60 seconds returned **HTTP 403 (`AccessDenied`)**, confirming automatic signature expiration.

---

## 📸 Execution Evidence

### 1. Object Versioning history active in the Amazon S3 console

<img src="./assets/01-s3-versioning-active.webp" alt="Amazon S3 console displaying retained versions of Lab3.txt" width="100%">

### 2. Authorized download via Pre-signed URL within the 60-second window

<img src="./assets/02-s3-presigned-url.webp" alt="Browser displaying successful download via active Pre-signed URL" width="100%">

### 3. HTTP 403 AccessDenied response after Pre-signed URL expiration

<img src="./assets/03-s3-presigned-url-expired.webp" alt="HTTP 403 AccessDenied error confirming Pre-signed URL expiration" width="100%">

> [!IMPORTANT]
> Account and bucket identifiers were masked following security best practices. The sample test file is stored in [src/Lab3.txt](./src/Lab3.txt).

---

## 💡 Key Learnings

- **Granular overwrite protection:** With versioning enabled, uploading a file with the same key never destroys prior contents; each write creates an immutable `Version ID`.
- **Stateless deterministic expiration:** Pre-signed URLs require no manual revocation logic; once the SigV4 TTL elapses, S3 rejects subsequent requests automatically.
- **Versioned bucket cleanup:** Deleting a versioned bucket requires purging all noncurrent object versions and *Delete Markers* first.

---

## 💰 Cost Awareness & Cleanup

| Resource | Free Tier? | Estimated Cost |
| --- | --- | --- |
| S3 Standard | ✅ 5 GB / month | $0.00 |
| **Estimated Total** | | **$0.00** |

**Teardown checklist:**

1. Toggle **Show versions** on the bucket and remove all object versions and *Delete Markers* (`Empty bucket`).
2. Delete the lab S3 bucket.

---

## 🔗 References

- [Blocking Public Access to Your Amazon S3 Storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html)
- [Using Versioning in S3 Buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html)
- [Downloading Objects Using Presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html)

---

## 🏷️ Competencies Demonstrated

`S3` `Block Public Access` `Versioning` `Lifecycle Rules` `Pre-signed URLs` `Glacier Instant Retrieval` `🟢 Foundational`

---

[← Back to Index](../../../README-en.md)
