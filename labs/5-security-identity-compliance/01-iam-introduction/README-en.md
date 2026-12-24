<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 01 — Introduction to AWS Identity and Access Management (IAM)

![Domain](https://img.shields.io/badge/Domain-Security%20%26%20Compliance-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Foundational-22C55E?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On-232F3E?style=flat-square)

## 🚀 Summary

Access Governance implementation focused on the **Least Privilege** principle. In this lab, I orchestrated identity controls through **AWS IAM** by establishing users, isolating permissions via groups, and defining exact restriction policies. I configured the environment to separate infrastructure administration (EC2) from data access (S3), preventing human errors and unauthorized access.

---

## 💼 Real-World Use Case

- **Industry:** Technology / Cloud Operations
- **Problem:** A company granted Administrator access to all employees to facilitate work. A mistake in a script by a new collaborator accidentally terminated two production database servers. Unlimited access allowed a human error to cause critical downtime.
- **Solution:** I implemented Role-Based Access Control (RBAC) with **AWS IAM**. I moved analysts and interns to the `S3-Support` group, which prohibits any access to the EC2 console. I placed responsible engineers in the `EC2-Admin` group. Each user now has individual traceable keys, making the incident impossible to repeat, as AWS blocks any action outside the defined policy.

---

## 🎯 Learning Objectives

- Create and audit individual **IAM Users** to ensure action traceability.
- Organize permissions in a scalable way using **User Groups**.
- Analyze and validate JSON-formatted policies (**IAM Policies**) for granular control.
- Simulate logins via *Account Alias* to validate the experience of different access profiles.
- Test the least privilege principle in practice through blocked access attempts (`Access Denied`).

---

## 🛠️ AWS Services Used

| Service | Task Role |
|---------|-----------|
| **AWS IAM** | Central management of identities, groups, and permissions. |
| **Amazon EC2** | Virtual servers used to test viewing and administration restrictions. |
| **Amazon S3** | Object storage used to validate data access isolation. |

---

## 🏗️ Solution Architecture

<div align="center">
  <img src="./assets/architecture-iam-introduction.drawio.svg" alt="Architectural Solution Flow" width="700">
</div>

---

## 🔒 Security & Well-Architected

- **Controls implemented in this lab:**
  - Strict **RBAC through IAM Groups** (`EC2-Support`, `EC2-Admin`, `S3-Support`) rather than attaching inline policies directly to individual users.
  - Hands-on validation of AWS IAM **Implicit Deny by Default** across restricted services.
- **Production Hardening:**
  - Replace long-lived IAM users with federated access through **AWS IAM Identity Center (SSO)**, hardware MFA, and short-lived sessions.
  - Run **IAM Access Analyzer** continuously to prune unused permissions and enforce **Permissions Boundaries**.

---

## 🖥️ Lab Steps

### 1. 🔍 Identity Creation (Users & Groups)

- **Action:** I created users `user-1`, `user-2`, and `user-3` and their corresponding organizational groups.
- **Observation:** I validated that without group or policy association, users operate under "Zero Trust" (fully blocked by default).

### 2. 🛡️ Policy Analysis (JSON Policies)

- **Action:** I inspected AWS-managed policies like `AmazonEC2ReadOnlyAccess`.
- **Technical Analysis:** I analyzed the JSON blocks ("Action", "Effect", "Resource") and created a custom *Inline* policy for `EC2-Admin`, specifically allowing `ec2:StartInstances` and `ec2:StopInstances` actions.

### 3. ⚙️ Association and Hierarchy

- **Action:** I associated each user with their specific group. `user-1` received S3 permissions, while `user-2` and `user-3` were focused on the EC2 ecosystem with different authority levels.

### 4. 🔗 Cross-Access Testing

- **Action:** I performed alternating logins to validate permissions.
- **Results:**
  - **User-1 (S3):** Succeeded in reading files in S3 but received `Access Denied` when attempting to access the EC2 console.
  - **User-2 (EC2 RO):** Viewed EC2 instances but was prevented from stopping them and had no access to S3.
  - **User-3 (EC2 Admin):** Successfully executed the `Stop` command on the instance.

---

## 📸 Execution Evidence

<details>
<summary><b>📸 Expand all 9 execution screenshots</b></summary>

### 1. Identity & Programmatic Access: Creation of 'user-1'

<img src="./assets/user1.webp" alt="Identity & Programmatic Access: Creation of user-1" width="100%">

### 2. Group Governance: Configuration of administrative permissions (EC2 Admin)

<img src="./assets/EC2-Admin-IAM-Global.webp" alt="Group Governance: Configuration of administrative permissions (EC2 Admin)" width="100%">

### 3. Group Governance: Support profiles (EC2 Support)

<img src="./assets/EC2-Support-IAM-Global.webp" alt="Group Governance: Support profiles (EC2 Support)" width="100%">

### 4. Group Governance: Data-focused support profiles (S3 Support)

<img src="./assets/S3-Support-IAM-Global.webp" alt="Group Governance: Data-focused support profiles (S3 Support)" width="100%">

### 5. Access Validation: Success in listing authorized S3 resources by User-1

<img src="./assets/user-1-s3.webp" alt="Access Validation: Success in listing authorized S3 resources by User-1" width="100%">

### 6. Access Validation: EC2 panel reading by User-2

<img src="./assets/user-2-ec2.webp" alt="Access Validation: EC2 panel reading by User-2" width="100%">

### 7. Isolation & Least Privilege: Denial (Access Denied) of EC2 administrative actions

<img src="./assets/user-2-error.webp" alt="Isolation & Least Privilege: Denial (Access Denied) of EC2 administrative actions" width="100%">

### 8. Isolation & Least Privilege: Denial (Access Denied) in reading S3 data

<img src="./assets/user-2-s3.webp" alt="Isolation & Least Privilege: Denial (Access Denied) in reading S3 data" width="100%">

### 9. Administrative Finality: Confirmation of critical command (Stop Instance) successfully executed by User-3

<img src="./assets/user-3-ec2.webp" alt="Administrative Finality: Confirmation of critical command (Stop Instance) successfully executed by User-3" width="100%">

</details>

---

## 💡 Key Learnings

- **Zero-Trust Standard:** In AWS, access is not granted by default. Users without associated policies cannot see anything in the console.
- **Preventative Security:** The absence of error messages may indicate excessive privilege. A secure environment should show permission errors when attempting to access resources outside the user's scope of work.

---

## 💰 Cost Awareness & Cleanup

| Resource | Free Tier? | Estimated Cost |
|----------|-----------|----------------|
| AWS IAM | ✅ Free and unlimited for identity management | $0.00 |

> ⚠️ Although IAM is free, the actions allowed by it (like starting EC2 instances) can generate costs. I always terminate test instances after validation.

**Teardown checklist:**

1. Remove users from IAM groups, detach policies, and delete the lab users, groups, and custom policies.

---

## 🔗 References

- [Security Best Practices in AWS IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)
- [IAM Policy Evaluation Logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html)
- [AWS IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html)
- [Blog Walkthrough: Technical Deep Dive](https://labs.caiocesar.tec.br/post/aws-identity-and-access-management-iam-or-laboratorio-aws)

---

## 🏷️ Competencies Demonstrated

`AWS IAM` `Least Privilege Principle` `Group Management` `JSON Policies` `RBAC` `Zero Trust` `🟢 Foundational`

---

[← Back to Index](../../../README-en.md)
