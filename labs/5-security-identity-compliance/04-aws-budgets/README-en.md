<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 04 — FinOps: Cost Governance with AWS Budgets

![Domain](https://img.shields.io/badge/Domain-Security%20%26%20Compliance-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Foundational-22C55E?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%28FinOps%29-232F3E?style=flat-square)

## 🚀 Summary

Cloud Financial Operations (FinOps) monitoring setup. In this lab, I configured a proactive monthly budget within the AWS infrastructure utilizing **AWS Budgets**. I defined customized thresholds to monitor billing variables and emit automated email alerts to protect the environment against unexpected expenses caused by idle resources or accidental overprovisioning.

---

## 💼 Real-World Use Case

- **Industry:** FinOps (Cloud Financial Operations)
- **Problem:** Data engineers at a startup provisioned high-performance EC2 and RDS instances for a weekend test and forgot to terminate them. By the end of the month, the company received an unexpected $2,400 invoice for idle hardware that generated no business value.
- **Solution:** I implemented a cost governance rule using AWS Budgets and set a spending cap for my testing environment. If the system detects that actual spending has exceeded 10% of the limit—or if the Forecast mathematical prediction shows the budget will be exceeded by month-end—it immediately sends me email alerts. This allows me to stop resources the moment spending goes off-track, potentially saving thousands in waste.

---

## 🎯 Learning Objectives

- Understand the AWS Pay-as-you-go economic model and the importance of continuous monitoring.
- Navigate the **Billing and Cost Management** dashboard to configure budget parameters.
- Create a **Cost Budget** with absolute values.
- Differentiate between "Actual" (real-time) and "Forecasted" (predictive) cost alerts.
- Configure automated email notification workflows integrated within the billing engine.

---

## 🛠️ AWS Services Used

| Service | Task Role |
|---------|-----------|
| **AWS Budgets** | Primary dashboard for creating and monitoring cost thresholds. |
| **Amazon SNS** | (Back-end) Native service responsible for processing and sending email alerts. |

---

## 🏗️ Solution Architecture

<div align="center">
  <img src="./assets/architecture-aws-budgets.drawio.webp" alt="Architectural Solution Flow" width="700">
</div>

---

## 🔒 Security & Well-Architected

- **Controls implemented in this lab:**
  - Proactive tracking of both **Actual** and **Forecasted** spend, doubling as an early-warning signal for account compromise (e.g., cryptojacking).
- **Production Hardening:**
  - Pair AWS Budgets with **AWS Cost Anomaly Detection** and **AWS Budgets Actions** routing alerts via SNS to Slack/PagerDuty or applying automated guardrails.
  - Enforce mandatory **Cost Allocation Tags** across accounts via AWS Organizations Tag Policies.

---

## 🖥️ Lab Steps

### 1. ⚙️ Budget Configuration

- **Action:** I accessed the Budgets dashboard and created a new "Cost Budget."
- **Implementation:** I defined a monthly recurring period and set a safety limit of **$10.00** to protect my account from credit card surprises.

### 2. 🛡️ Notification Threshold Setup

- **Action:** I configured alert rules so the budget is not just a passive chart.
- **Rule:** I set a threshold of 10%. As soon as the actual billing hits $1.00, an email is automatically sent to my administrative inbox.

### 🔍 3. Implementation Validation

- **Action:** I reviewed the budget summary. The console confirmed the tracking activation, displaying the current consumption at 0%. Now, any resource I forget to shut down will be flagged by the system before the cost becomes a problem.

---

## 📸 Execution Evidence

### 1. Governance Summary: Summary governance view with my budget active and tracking

<img src="./assets/01-overview-aws-budgets.webp" alt="Governance Summary: Summary governance view with my budget active and tracking" width="100%">

### 2. Guardrail Logic: Setting the 10% limit for the actual spending alert

<img src="./assets/02-edit-budget-step1.webp" alt="Guardrail Logic: Setting the 10% limit for the actual spending alert" width="100%">

### 3. Actionable Alerts: Configuration for optional automatic actions

<img src="./assets/03-edit-budget-step2.webp" alt="Actionable Alerts: Configuration for optional automatic actions" width="100%">

### 4. Consolidated Protection: Final review of consolidated financial protection parameters

<img src="./assets/04-edit-budget-revisao.webp" alt="Consolidated Protection: Final review of consolidated financial protection parameters" width="100%">

---

## 💡 Key Learnings

- **Cloud vs. On-Premise:** In a physical datacenter, an idle server "doesn't cost more" at month-end. In AWS, every minute counts. Budgets teach the architect to maintain a FinOps mindset.
- **Security for Learning Environments:** Every educational setup needs a financial cap. This prevents a technical error from resulting in debt.
- **Advanced Automation:** I discovered it's possible to configure Budgets to not only send e-mails but also trigger Lambda functions that automatically shut down instances (Preventative Shutdown) once a threshold is reached.

---

## 💰 Cost Awareness & Cleanup

| Resource | Free Tier? | Estimated Cost |
|----------|-----------|----------------|
| AWS Budgets | ✅ The first 2 budgets are free indefinitely | $0.00 |

**Teardown checklist:**

1. Keeping a *Zero-Spend* or monthly ceiling budget active is recommended (the first two budgets are free).
2. To remove the test budget, delete it under **Billing and Cost Management → Budgets**.

---

## 🔗 References

- [Managing Your Costs with AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)
- [Detecting Unusual Spend with AWS Cost Anomaly Detection](https://docs.aws.amazon.com/cost-management/latest/userguide/manage-ad.html)
- [AWS Well-Architected Cost Optimization Pillar](https://docs.aws.amazon.com/wellarchitected/latest/cost-optimization-pillar/welcome.html)
- [Blog Walkthrough: Technical Deep Dive](https://labs.caiocesar.tec.br/post/criando-um-orcamento-na-aws-com-budgets-or-laboratorio-aws)

---

## 🏷️ Competencies Demonstrated

`AWS Budgets` `Cost Management` `Alerts` `FinOps` `Billing & Cost Explorer` `🟢 Foundational`

---

[← Back to Index](../../../README-en.md)
