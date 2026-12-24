<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 07 — S3 Event Notifications with Amazon SNS and SQS

![Domain](https://img.shields.io/badge/Domain-Serverless-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Advanced-EF4444?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%2B%20Policy-232F3E?style=flat-square)

## 🚀 Summary

Event-Driven Auditing and Storage Notifications: In this lab, I implemented a reactive architecture to monitor and audit changes in an **Amazon S3** bucket. I configured S3 to trigger **Event Notifications** whenever an object was created or deleted, sending these signals to an **Amazon SNS Topic**. The notification hub simultaneously distributed the data to an email alert and an **Amazon SQS** queue, which served as a persistent buffer for future auditing. I focused on configuring **Resource-Based Policies** for secure communication and formatting data using **Raw Message Delivery** between services.

---

## 💼 Real-World Use Case

- **Industry:** Data Governance and Information Security
- **Problem:** An entertainment company stores valuable assets (videos, audios) in S3 buckets. Recently, files were accidentally deleted, and no one knew by whom or when. The security team needed immediate alerts for critical cases and a persistent log of all operations for forensic analysis, without paying for expensive third-party monitoring or manual API polling.
- **Solution:** I implemented native S3 triggers. Now, the instant a file is uploaded or deleted, the infrastructure reacts. The CISO receives an automatic email alert via SNS, and all operation metadata is injected into an "immutable" SQS queue, where an auditing system can process logs at its own pace, ensuring no file modification goes unnoticed.

---

## 🎯 Learning Objectives

- Configure **S3 Event Notifications** to react to `s3:ObjectCreated` and `s3:ObjectRemoved` triggers.
- Provision and integrate an **Amazon SNS Topic** for parallel event distribution (Fan-out).
- Implement an **Amazon SQS queue** as a durable destination for event auditing.
- Master writing **Resource-Based Policies (JSON)** to authorize services (S3 and SNS) to interact.
- Enable **Raw Message Delivery** in SNS to ensure the payload reaches the SQS queue without unnecessary metadata headers.
- Validate full file traceability from upload to final email alert and queue log.

---

## 🛠️ AWS Services Used

| Service | Task Role |
|---------|-----------|
| **Amazon S3** | Event source monitoring object creation and deletion. |
| **Amazon SNS** | Messaging bus notifying multiple destinations (Email and SQS). |
| **Amazon SQS** | Durable, asynchronous repository for audit log retention. |
| **AWS IAM** | Access policies to ensure secure integration. |

---

## 🏗️ Solution Architecture

<div align="center">
  <img src="./assets/architecture-s3-sns-sqs-events.drawio.webp" alt="S3 + SNS + SQS Architecture" width="700">
</div>

---

## 🔒 Security & Well-Architected

- **Controls implemented in this lab:**
  - [src/sns-policy.json](./src/sns-policy.json) and [src/sqs-policy.json](./src/sqs-policy.json) use modern IAM `2012-10-17` policies enforcing both **`aws:SourceArn` and `aws:SourceAccount`** to prevent Cross-Service Confused Deputy attacks.
  - Native event-driven notifications eliminate inefficient S3 bucket polling.
- **Production Hardening:**
  - Enable **SSE-KMS** across S3, SNS, and SQS (granting `s3.amazonaws.com` KMS permissions on the SNS key policy).
  - Route S3 events to **Amazon EventBridge** when rich schema filtering, archiving, or event replay is required.

---

## 🖥️ Lab Steps

### 1. ⚙️ Messaging Infrastructure

- **Action:** I provisioned the `notificacoes-s3` SNS topic and the `fila-eventos-s3` SQS queue.
- **Configuration:** I subscribed both my email and the SQS queue to the SNS topic to receive events simultaneously.

### 2. 🛡️ Security and Permissions (JSON Policies)

- **Action:** I updated the SNS and SQS Access Policies.
- **JSON:** I inserted statements explicitly allowing the S3 bucket to publish messages to the SNS topic and the SNS topic to send messages to the SQS queue, following the least privilege principle using ARNs.

### 3. 🔍 S3 Trigger Configuration

- **Action:** I accessed the bucket properties and enabled "Event Notifications".
- **Filter:** I chose the `All object create events` and `All object removal events` event types, pointing the destination to the SNS topic created earlier.

### 4. 🧰 Operational Validation

- **Simulation:** I uploaded a test image to the bucket.
- **Result:** I received the email alert within seconds and used the "Send and receive messages" feature in SQS to see the JSON payload containing the filename, size, and source IP.

---

## 📸 Execution Evidence

### 1. Alert Received via Email (SNS)

<img src="./assets/01-s3-email-notification.webp" alt="Alert Received via Email (SNS)" width="100%">

### 2. Payload Received in Queue (SQS)

<img src="./assets/02-sqs-message-received.webp" alt="Payload Received in Queue (SQS)" width="100%">

---

## 💡 Key Learnings

- **Active S3 Participation:** I learned that storage doesn't have to be passive; it can drive complex automations without servers running polling scripts.
- **Raw Message Delivery Importance:** I understood that formatting payloads as "Raw" when sending to SQS makes it much easier for downstream systems to process, as they don't have to strip the SNS XML envelope.
- **Resource-Based Policies Security:** I reinforced the practice that in AWS, access isn't guaranteed by connection alone, but by explicit policies authorizing Service A to "write" to Service B using their ARNs.

---

## 💰 Cost Awareness & Cleanup

| Resource | Free Tier? | Estimated Cost |
|----------|-----------|----------------|
| Amazon S3 | ✅ Standard bucket actions (5GB) | $0.00 |
| Amazon SNS | ✅ 1 Million free notifications/month | $0.00 |
| Amazon SQS | ✅ 1 Million free requests/month | $0.00 |
| **Estimated Total** | | **$0.00** |

**Teardown checklist:**

1. Remove the **Event Notification** on the S3 bucket, then empty and delete the bucket.
2. Delete the **Amazon SNS** subscription/topic and the **Amazon SQS** queue.

---

## 🔗 References

- [Amazon S3 Event Notifications](https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html)
- [Granting Permissions to Publish Event Notification Messages to SNS/SQS](https://docs.aws.amazon.com/AmazonS3/latest/userguide/grant-destinations-permissions-to-s3.html)
- [Using Amazon EventBridge with Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventBridge.html)
- [Blog Walkthrough: Technical Deep Dive](https://labs.caiocesar.tec.br/post/s3-event-notifications-com-amazon-sns-e-sqs)

---

## 🏷️ Competencies Demonstrated

`S3 Events` `Amazon SNS` `Amazon SQS` `JSON Policies` `Data Auditing` `🔴 Advanced`

---

[← Back to Index](../../../README-en.md)
