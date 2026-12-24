<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 05 — SNS Topic, SQS Queues, and Dead-Letter Queue (DLQ)

![Domain](https://img.shields.io/badge/Domain-Serverless-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Intermediate-F59E0B?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%2B%20Policy-232F3E?style=flat-square)

## 🚀 Summary

Asynchronous Messaging and Distributed Resilience: In this lab, I implemented a highly resilient messaging architecture using **Amazon SNS** and **Amazon SQS**. I configured a Pub/Sub model to decouple communication between services and implemented a **Dead-Letter Queue (DLQ)** to handle processing failures. I ensured error tolerance through a **Redrive Policy**, allowing messages that fail processing to be isolated for analysis without interrupting the system's main workflow.

---

## 💼 Real-World Use Case

- **Industry:** Fintech and Microservices
- **Problem:** A legacy billing system tried to process thousands of invoices in batches. If a single invoice had corrupt data, the PDF script would crash, halting the entire processing queue. This delayed the delivery of all other valid invoices and caused operational losses.
- **Solution:** I decoupled the system using SQS and SNS. Now, each invoice request is an individual message. If an invoice fails (for example, 3 consecutive times), the Main Queue automatically removes it and sends it to a **Dead-Letter Queue (DLQ)**. This allows the system to continue processing subsequent invoices normally, while I can analyze only the failed messages in the DLQ to fix the specific data error.

---

## 🎯 Learning Objectives

- Create and configure **SNS Topics** for message distribution (Fan-out).
- Provision standard **SQS Queues** for asynchronous task storage.
- Implement **Dead-Letter Queues (DLQ)** to isolate problematic messages (Poison Messages).
- Configure **Redrive Policies** with the `maxReceiveCount` parameter to control reprocessing attempts.
- Apply **Resource-Based Policies** on SQS to allow SNS to securely send messages to the queue.
- Simulate processing failures and validate the automatic migration of messages to the DLQ.

---

## 🛠️ AWS Services Used

| Service | Task Role |
|---------|-----------|
| **Amazon SNS** | Notification bus that distributes messages to subscribers. |
| **Amazon SQS** | Processing (Main) and contingency (DLQ) queues. |
| **AWS IAM** | Access policies to enable secure integration between SNS and SQS. |

---

## 🏗️ Solution Architecture

<div align="center">
  <img src="./assets/architecture-sns-sqs-dlq.drawio.webp" alt="SNS + SQS DLQ Architecture" width="700">
</div>

---

## 🔒 Security & Well-Architected

- **Controls implemented in this lab:**
  - **Dead-Letter Queue (DLQ)** with `maxReceiveCount` isolates poison-pill messages, preventing endless retry loops and consumer degradation.
  - [src/sqs-queue-policy.json](./src/sqs-queue-policy.json) restricts SNS `sqs:SendMessage` using both **`aws:SourceArn` and `aws:SourceAccount`** (Confused Deputy protection).
- **Production Hardening:**
  - Enable **SSE-KMS** on the SNS topic and both SQS queues (main and DLQ), enforcing `aws:SecureTransport`.
  - Configure a **CloudWatch Alarm** on DLQ `ApproximateNumberOfMessagesVisible > 0` and use **SQS DLQ Redrive** once root causes are patched.

---

## 🖥️ Lab Steps

### 1. ⚙️ Queue Structure (SQS)

- **Action:** I created two queues: `Orders_Queue` and `Orders_DLQ`.
- **Configuration:** In the main queue (`Orders_Queue`), I enabled the Dead-Letter Queue by selecting `Orders_DLQ` and set the `Maximum receives` to 3.

### 2. 🛡️ Distribution Channel (SNS)

- **Action:** I created an SNS topic named `Order_Events`.
- **Subscription:** I added `Orders_Queue` as a subscriber to this topic.
- **Permission:** I updated the SQS Access Policy to allow my SNS topic's ARN to perform the `sqs:SendMessage` action.

### 3. 🔍 "Poison Message" Simulation

- **Action:** I sent a test message via the SNS console.
- **Controlled Failure:** In the SQS console, I viewed the message but did not delete it (simulating a worker error that fails to complete processing). I repeated this "read" process 3 times.

### 4. 🧰 DLQ Verification

- **Result:** After the third failed attempt, the message disappeared from the main queue and instantly appeared in `Orders_DLQ`, proving that the Redrive mechanism worked and the message was successfully isolated.

---

## 📸 Execution Evidence

<details>
<summary><b>📸 Expand all 11 execution screenshots</b></summary>

### 1. Creating SQS Queues

<img src="./assets/01-create-queues.webp" alt="Creating SQS Queues" width="100%">

### 2. DLQ Configuration

<img src="./assets/02-create-queue-dlq.webp" alt="DLQ Configuration" width="100%">

### 3. Main Queue Configuration and Redrive Policy

<img src="./assets/03-create-queue-principal.webp" alt="Main Queue Configuration and Redrive Policy" width="100%">

### 4. Creating SNS Topic

<img src="./assets/04-create-topic.webp" alt="Creating SNS Topic" width="100%">

### 5. Queue Subscription to Topic

<img src="./assets/05-create-subscription.webp" alt="Queue Subscription to Topic" width="100%">

### 6. Editing Queue Access Policy

<img src="./assets/06-edit-queue-policy.webp" alt="Editing Queue Access Policy" width="100%">

### 7. SNS Message Publishing Test

<img src="./assets/07-publish-message.webp" alt="SNS Message Publishing Test" width="100%">

### 8. Message Sent and Available in Queue

<img src="./assets/08-send-and-receive-messages.webp" alt="Message Sent and Available in Queue" width="100%">

### 9. Message Isolated in DLQ After Failures

<img src="./assets/09-overview-sqs-dlq.webp" alt="Message Isolated in DLQ After Failures" width="100%">

### 10. Main Queue Overview

<img src="./assets/10-overview-sqs-principal.webp" alt="Main Queue Overview" width="100%">

### 11. SNS Topic Overview

<img src="./assets/11-overview-sns-topic.webp" alt="SNS Topic Overview" width="100%">

</details>

---

## 💡 Key Learnings

- **Systemic Resilience:** Using a DLQ prevents worker blockage. If a message is "poisonous" and breaks code, it should not block healthy messages forever.
- **Decoupling Principle:** SNS does not need to know if the queue is full or offline. It delivers the message, and SQS ensures retention until processing is possible.
- **Access Policies (IAM):** I learned that for SNS to talk to SQS, "subscribing" is not enough; the Queue must give explicit authorization for the Topic to write to it.

---

## 💰 Cost Awareness & Cleanup

| Resource | Free Tier? | Estimated Cost |
|----------|-----------|----------------|
| Amazon SNS | ✅ 1 Million free publications/month | $0.00 |
| Amazon SQS | ✅ 1 Million free requests/month | $0.00 |
| **Estimated Total** | | **$0.00** |

**Teardown checklist:**

1. Delete the **Amazon SNS** subscription and topic.
2. Delete both the primary **Amazon SQS** queue and its **Dead-Letter Queue (DLQ)**.

---

## 🔗 References

- [Using Amazon SQS Dead-Letter Queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html)
- [Subscribing an Amazon SQS Queue to an Amazon SNS Topic](https://docs.aws.amazon.com/sns/latest/dg/sns-sqs-as-subscriber.html)
- [Security Best Practices for Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-security-best-practices.html)
- [Blog Walkthrough: Technical Deep Dive](https://labs.caiocesar.tec.br/post/sns-sqs-e-dead-letter-queue-mensageria-assincrona-e-resiliencia-na-aws)

---

## 🏷️ Competencies Demonstrated

`Amazon SNS` `Amazon SQS` `Dead-Letter Queue (DLQ)` `Asynchronous Messaging` `Microservices` `Data Resilience` `🟡 Intermediate`

---

[← Back to Index](../../../README-en.md)
