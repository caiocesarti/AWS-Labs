<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 04 — Amazon EC2 Auto Scaling and Application Load Balancer (ALB)

![Domain](https://img.shields.io/badge/Domain-Compute-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Intermediate-F59E0B?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%2B%20Script-232F3E?style=flat-square)

## 🚀 Summary

Deployment of a Multi-AZ distributed web architecture built for high availability and automated horizontal scaling. This lab replaces standalone EC2 instances with a versioned **Launch Template**, an **Auto Scaling Group (ASG)** enforcing desired capacity, and an **Application Load Balancer (ALB)** distributing HTTP traffic exclusively to healthy targets.

---

## 💼 Real-World Use Case

- **Industry:** E-commerce / Media & News Portals
- **Problem:** A web portal handles low traffic overnight but experiences abrupt traffic surges from 100 to 100,000 concurrent requests during major events. Static servers quickly exhaust CPU and memory, leading to timeouts and customer-facing downtime.
- **Solution:** Pair an **ALB** with an **ASG** backed by versioned **Launch Templates**. The ASG scales instances horizontally across multiple Availability Zones based on demand while the ALB performs continuous health checks and routes requests only to healthy instances.

---

## 🎯 Learning Objectives

- Author a versioned **Launch Template** with automated *User Data* bootstrapping using IMDSv2.
- Provision an Internet-facing **Application Load Balancer (ALB)** with HTTP listeners and Multi-AZ Target Groups.
- Configure an **Auto Scaling Group (ASG)** with explicit capacity boundaries (`Min: 2`, `Desired: 2`, `Max: 4`).
- Verify high availability and load distribution across instances running in separate Availability Zones.

---

## 🛠️ AWS Services Used

| Service | Role in Lab |
| --- | --- |
| **Amazon EC2** | Stateless web compute instances managed automatically by the ASG. |
| **EC2 Launch Template** | Versioned blueprint defining AMI, instance type, Security Group, and *User Data*. |
| **EC2 Auto Scaling Group** | Maintains desired fleet capacity, replaces unhealthy instances, and scales horizontally. |
| **Application Load Balancer** | Layer 7 (HTTP/HTTPS) load balancer performing health checks and Multi-AZ routing. |

---

## 🏗️ Solution Architecture

<div align="center">
  <img src="./assets/architecture-auto-scaling-alb.webp" alt="Multi-AZ architecture with Application Load Balancer and EC2 Auto Scaling Group" width="700">
</div>

---

## 🔒 Security & Well-Architected

- **Controls implemented in this lab:**
  - [src/user-data.sh](./src/user-data.sh) retrieves instance metadata strictly via **IMDSv2** (`X-aws-ec2-metadata-token`), preventing SSRF metadata theft.
  - Upper scaling cap (`Max: 4`) acts as a FinOps guardrail against runaway scaling costs.
  - Multi-AZ redundancy with automated self-healing driven by ALB health checks.
- **Production Hardening:**
  - Place ASG instances strictly inside **private subnets** (no public IPs), keeping only the ALB in public subnets.
  - Restrict EC2 Security Group ingress to accept traffic **only from the ALB Security Group** (SG chaining), never `0.0.0.0/0`.
  - Terminate **HTTPS (TLS 1.3)** on the ALB with **AWS Certificate Manager (ACM)**, redirect HTTP (80) to HTTPS (443), and attach **AWS WAF**.

---

## 🖥️ Lab Steps

### 1. 📋 Launch Template Creation

- **Action:** Created a versioned *Launch Template* specifying Amazon Linux 2023, `t3.micro`, and a bootstrap *User Data* script.
- **Automation:** The script installs Apache (`httpd`) and dynamically renders `Instance ID`, `Availability Zone`, and `hostname` via IMDSv2.
- **Source code:** [src/user-data.sh](./src/user-data.sh).

### 2. ⚖️ Application Load Balancer (ALB) Setup

- **Action:** Provisioned an Internet-facing ALB spanning at least two Availability Zones.
- **Target Group:** Created an HTTP Target Group on port `80` with active Health Checks targeting `/index.html`.

### 3. 📈 Auto Scaling Group (ASG) Orchestration

- **Action:** Linked the *Launch Template* and the ALB *Target Group* inside the Auto Scaling Group.
- **Capacity Thresholds:**
  - **Desired:** `2` running instances at steady state.
  - **Minimum:** `2` instances to preserve Multi-AZ fault tolerance.
  - **Maximum:** `4` instances to cap infrastructure spend.

### 4. 🧪 Load Distribution Verification

- **Action:** Accessed the ALB public DNS name in a browser and issued repeated requests.
- **Result:** The ALB alternated requests between Server 01 and Server 02 across separate Availability Zones, validating active load balancing.

---

## 📸 Execution Evidence

### 1. HTTP response served by Server 01 via the ALB DNS endpoint

<img src="./assets/01-alb-server-1.webp" alt="Browser displaying HTTP response served by Server 01 via ALB DNS" width="100%">

### 2. Load balancer routing subsequent request to Server 02 in a second AZ

<img src="./assets/02-alb-server-2.webp" alt="Browser displaying HTTP response routed by ALB to Server 02" width="100%">

> [!IMPORTANT]
> Account and network identifiers were masked following public repository security best practices.

---

## 💡 Key Learnings

- **Decoupled scaling and routing:** The ASG manages compute lifecycle while the ALB abstracts ephemeral private IPs behind a single resilient DNS endpoint.
- **Automated self-healing:** When an instance fails ALB health checks, the ASG automatically drains traffic, terminates the unhealthy node, and launches a clean replacement.
- **Launch Templates over Launch Configurations:** Launch Templates support immutable versioning, mixed instance policies, and modern security controls such as enforced IMDSv2.

---

## 💰 Cost Awareness & Cleanup

| Resource | Free Tier? | Estimated Cost |
| --- | --- | --- |
| EC2 (`t3.micro` × 2–4) | ✅ 750h/mo (12 months) | $0.00 |
| Application Load Balancer | ✅ 750h/mo + 15 LCUs (12 months) | $0.00 |
| **Estimated Total** | | **$0.00** |

**Teardown checklist:**

1. Delete the **Auto Scaling Group** first (automatically terminates managed EC2 instances).
2. Delete the **Application Load Balancer** and its **Target Group**.
3. Delete the **Launch Template** and custom **Security Groups**.

---

## 🔗 References

- [Amazon EC2 Auto Scaling User Guide](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html)
- [Application Load Balancers — Elastic Load Balancing](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/introduction.html)
- [Launch Instances from a Launch Template](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-launch-templates.html)
- [Use IMDSv2 — Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html)

---

## 🏷️ Competencies Demonstrated

`Auto Scaling Group` `ALB` `Launch Template` `Multi-AZ` `High Availability` `Health Check` `Horizontal Scaling` `IMDSv2` `🟡 Intermediate`

---

[← Back to Index](../../../README-en.md)
