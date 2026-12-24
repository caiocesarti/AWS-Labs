<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 07 — Performing a Basic Audit of your AWS Environment

![Domain](https://img.shields.io/badge/Domain-Security%20%26%20Compliance-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Intermediate-F59E0B?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%28Audit%29-232F3E?style=flat-square)

## 🚀 Summary

Security Posture Validation and Compliance Auditing. In this lab, I conducted a deep dive into extracting security evidence and network controls. I simulated the actions of a security analyst, covering identity verification via the IAM Simulator, evaluation of firewall rules (Security Groups), checking network ACLs (VPC NACLs), and forensic analysis through CloudTrail logs stored in S3.

---

## 💼 Real-World Use Case

- **Industry:** Governance, Risk, and Compliance (GRC)
- **Problem:** A fintech investment fund initiated a technical audit (Due Diligence) of a startup before an acquisition. They needed proof that critical databases were not exposed to the public internet and that developers lacked the permissions to delete production resources on their own.
- **Solution:** As the cloud architect, I led the technical audit by providing formal evidence. I used the **IAM Policy Simulator** to prove that the `User-1` account is restricted from deleting groups or databases. I mapped the **Security Groups** and **VPC NACLs** to witness that only specific management ports are open. Finally, I extracted raw **AWS CloudTrail** logs directly from S3 to show the complete history of account actions, ensuring the transparency and security required by the buyers.

---

## 🎯 Learning Objectives

- Consolidate evidence extraction by analyzing user permissions in **AWS IAM**.
- Validate security blockages in real-time using the **IAM Policy Simulator**.
- Inspect host-level firewalls via **Amazon EC2 Security Groups**.
- Map subnet barriers using **VPC NACLs (Network Access Control Lists)**.
- Track and analyze API calls by extracting raw JSON files from **AWS CloudTrail**.
- Ensure the integrity of audit logs stored in **Amazon S3**.

---

## 🛠️ AWS Services Used

| Service | Task Role |
|---------|-----------|
| **AWS IAM** | Identity policy validation and simulation (Policy Simulator). |
| **Amazon EC2** | Target of firewall inspections and access rule analysis. |
| **Amazon VPC** | Logic network isolation and NACL rule analysis. |
| **AWS CloudTrail** | Recording and tracking all account management events. |
| **Amazon S3** | Long-term storage for compressed audit log files. |

---

## 🏗️ Solution Architecture

<div align="center">
  <img src="./assets/architecture-aws-basic-audit.drawio.webp" alt="Network and Identity Audit Architecture" width="700">
</div>

---

## 🔒 Security & Well-Architected

- **Controls implemented in this lab:**
  - Structured 3-layer posture review: **Identity (IAM Users/Policies/MFA)**, **Network Perimeter (VPC/Security Groups)**, and **Forensic Logging (CloudTrail/S3)**.
  - Detection of high-risk misconfigurations including wildcard policies (`*`), exposed admin ports (`0.0.0.0/0`), and logging gaps.
- **Production Hardening:**
  - Automate continuous posture monitoring with **AWS Security Hub** (CIS & FSBP standards), **AWS Config**, and **Amazon GuardDuty**.
  - Pair **IAM Access Analyzer** with automated remediation via **EventBridge + SSM Automation**.

---

## 🖥️ Lab Steps

### 1. ⚙️ Identity Audit (IAM)

- **Action:** I evaluated the restrictions of the `user-1` profile. Instead of manually reviewing hundreds of lines of JSON, I processed a simulator test to confirm the user receives a "Denied" status when attempting to delete resources, proving the policies' effectiveness.

### 2. 🛡️ Firewall and Network Audit (VPC/EC2)

- **Action:** I inspected Security Groups to ensure sensitive protocols (like SSH) were restricted to authorized company IPs.
- **Validation:** I verified the VPC NACLs to witness a second, stateless defense layer that prevents unauthorized outbound traffic, reinforcing database isolation.

### 3. 🔍 Forensic Log Extraction (S3/CloudTrail)

- **Action:** I manually recovered the `.json.gz` files stored in the S3 audit bucket.
- **Analysis:** I opened the raw files to validate the origin (IP, user, and timestamp) of API calls, generating the final report that proves full traceability of the environment.

---

## 📸 Execution Evidence

<details>
<summary><b>📸 Expand all 8 execution screenshots</b></summary>

### 1. Identity Audit: Restriction validation via IAM Policy Simulator

<img src="./assets/IAM-Policy-Simulator.webp" alt="Identity Audit: Restriction validation via IAM Policy Simulator" width="100%">

### 2. Network Audit: Inbound rule inspection in the Security Group

<img src="./assets/Acls-Inbound.webp" alt="Network Audit: Inbound rule inspection in the Security Group" width="100%">

### 3. Access Control: NACL configuration acting at the subnet level

<img src="./assets/acls-VPC-Console.webp" alt="Access Control: NACL configuration acting at the subnet level" width="100%">

### 4. Resource Inventory: EBS volume details associated with the instance

<img src="./assets/Volume-details-EC2.webp" alt="Resource Inventory: EBS volume details associated with the instance" width="100%">

### 5. Monitoring: Performance and health metrics in CloudWatch

<img src="./assets/Metrics-CloudWatch.webp" alt="Monitoring: Performance and health metrics in CloudWatch" width="100%">
<img src="./assets/Metrics-CloudWatch-instance.webp" alt="Monitoring: Performance and health metrics in CloudWatch" width="100%">

---

### 6. Traceability: CloudTrail audit trail details

<img src="./assets/Trail-details-CloudTrail.webp" alt="Traceability: CloudTrail audit trail details" width="100%">

### 7. Forensic Storage: Raw and compressed logs saved in S3

<img src="./assets/logs-S3-bucket-S3.webp" alt="Forensic Storage: Raw and compressed logs saved in S3" width="100%">

</details>

---

## 💡 Key Learnings

- **Defense in Depth:** I learned that a strong Security Group does not replace the need for a solid NACL. If a human error opens the server firewall, the network rule (VPC) still provides a safety net.
- **Traceability is Crucial:** Without immutable logs in S3, investigations into "who deleted what" are built on assumptions. CloudTrail provides the irrefutable proof required for legal compliance.
- **Policy Simulation:** The IAM Simulator saves hours of "trial and error." It allows us to predict the behavior of complex permissions before granting access to users.

---

## 💰 Cost Awareness & Cleanup

| Resource | Free Tier? | Estimated Cost |
|----------|-----------|----------------|
| IAM Policy Simulator | ✅ Free | $0.00 |
| AWS CloudTrail | ✅ First trail is free | $0.00 |
| Amazon VPC | ✅ Network configuration is free | $0.00 |

**Teardown checklist:**

1. Primarily a read-only audit workflow; confirm no temporary test resources remain provisioned in the account.

---

## 🔗 References

- [AWS Security Hub User Guide](https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub.html)
- [AWS IAM Access Analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html)
- [AWS Well-Architected Security Pillar](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html)
- [Blog Walkthrough: Technical Deep Dive](https://labs.caiocesar.tec.br/post/auditoria-de-identidade-e-ambiente-aws-or-laboratorio-aws)

---

## 🏷️ Competencies Demonstrated

`IAM Policy Simulator` `VPC NACL` `Security Groups` `AWS CloudTrail` `Security Auditing` `S3 Log Analytics` `🟡 Intermediate`

---

[← Back to Index](../../../README-en.md)
