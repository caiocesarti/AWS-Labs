<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 04 — Amazon EBS: Provisioning, Linux Mounting, and Auto-Snapshot Policies

![Domain](https://img.shields.io/badge/Domain-Storage-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Intermediate-F59E0B?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%2B%20Script-232F3E?style=flat-square)

## 🚀 Summary

Provisioning of persistent SSD block storage (**Amazon EBS `gp3`**) decoupled from **Amazon EC2** compute lifecycle, safe Linux filesystem formatting and mounting (`ext4` + UUID persistence in `/etc/fstab`), and automated daily incremental snapshots via **Amazon Data Lifecycle Manager (DLM)**.

---

## 💼 Real-World Use Case

- **Industry:** Databases / Core Infrastructure
- **Problem:** A Linux database server experiences an OS failure or unexpected instance termination. If critical database files live solely on a root volume with `DeleteOnTermination` enabled (or on ephemeral *Instance Store*), data loss is permanent.
- **Solution:** Apply the **Stateless Compute, Stateful Storage** pattern: keep the OS on the root volume while storing application data on a dedicated **Amazon EBS (`gp3`)** volume mounted at `/mnt/dados`. On compute failure, the volume can be detached and re-attached to a replacement EC2 instance in the same AZ, while **DLM** policies automate daily tag-filtered incremental snapshots with 7-day retention.

---

## 🎯 Learning Objectives

- Decouple OS storage (root volume) from a dedicated secondary **Amazon EBS (`gp3`)** data volume.
- Inspect block devices on Linux (`lsblk`), verify empty volumes (`file -s`), format with `ext4` (`mkfs`), and mount at `/mnt/dados`.
- Persist mounts across reboots via filesystem UUID in `/etc/fstab` (preventing NVMe device naming drift).
- Create a tag-targeted **EBS Snapshot Lifecycle Policy** in **Amazon Data Lifecycle Manager (DLM)** (`Backup=True`) with 7-snapshot rolling retention.

---

## 🛠️ AWS Services Used

| Service | Role in Lab |
| --- | --- |
| **Amazon EC2** | Linux compute instance attaching and mounting the secondary data volume. |
| **Amazon EBS (`gp3`)** | Persistent SSD block storage decoupled from the EC2 instance lifecycle. |
| **Amazon Data Lifecycle Manager (DLM)** | Automates daily incremental EBS snapshot creation and retention based on tags. |

---

## 🏗️ Solution Architecture

```mermaid
graph TD
    EC2["Amazon EC2 (Linux)"] -->|Attach| EBS_ROOT[("EBS Root Volume (OS)")]
    EC2 -->|Mount /mnt/dados| EBS_DATA[("EBS Secondary Volume (gp3)")]
    DLM["Data Lifecycle Manager"] -.->|"Tag Filter: Backup=True"| EBS_DATA
    DLM -.->|"Daily Incremental Snapshot"| SNAP["EBS Snapshot (7-day retention)"]

    style EC2 fill:#ff9900,stroke:#232f3e,stroke-width:2px,color:#fff
    style EBS_DATA fill:#3b48cc,stroke:#232f3e,stroke-width:2px,color:#fff
    style DLM fill:#232f3e,stroke:#ff9900,stroke-width:2px,color:#fff
```

---

## 🔒 Security & Well-Architected

- **Controls implemented in this lab:**
  - [src/mount-ebs.sh](./src/mount-ebs.sh) checks the device with `file -s` before running `mkfs -t ext4` to prevent formatting volumes with existing data, and persists the mount by UUID with `nofail`.
  - Tag-scoped DLM targeting (`Backup=True`) prevents redundant snapshots of ephemeral volumes and keeps costs predictable.
- **Production Hardening:**
  - Enable account/region-wide **EBS Encryption by Default** backed by a **KMS CMK** (automatically encrypting volumes and snapshots).
  - Replace direct SSH access (port 22) with **AWS Systems Manager (SSM) Session Manager** so no inbound ports are exposed.
  - Enable cross-region snapshot copy in DLM (or **AWS Backup** with Vault Lock) for multi-region Disaster Recovery.

---

## 🖥️ Lab Steps

### 1. 📋 EC2 and Secondary EBS Volume Provisioning

- **Action:** Launched a Linux EC2 instance with a default root volume and attached an additional **EBS `gp3`** data volume tagged `Backup=True`.

### 2. 💻 Linux Formatting, Mounting, and Persistence

- **Action:** Connected to the instance and executed the workflow in [src/mount-ebs.sh](./src/mount-ebs.sh):
  - Inspected attached block devices with `lsblk` (`/dev/xvdf` or `/dev/nvme1n1` on Nitro instances).
  - Verified the device had no existing filesystem (`sudo file -s /dev/xvdf`) before formatting as `ext4` (`sudo mkfs -t ext4 /dev/xvdf`).
  - Created `/mnt/dados`, mounted the volume, and appended a persistent UUID entry via `blkid` to `/etc/fstab`.

### 3. ⏱️ Automated Snapshots with Data Lifecycle Manager (DLM)

- **Action:** Created a **Data Lifecycle Manager** policy targeting volumes tagged `Backup=True` with a daily schedule and rolling retention of **7 incremental snapshots**.

---

## 📸 Execution Evidence

### 1. Secondary EBS volume attached and `in-use` on the EC2 instance

<img src="./assets/01-ebs-volume-attached.webp" alt="EC2 console showing secondary EBS volume attached in-use" width="100%">

### 2. Linux `df -h` output confirming `ext4` mount at `/mnt/dados`

<img src="./assets/02-ebs-mounted-linux.webp" alt="Linux terminal df -h output confirming EBS volume mounted at /mnt/dados" width="100%">

### 3. Daily snapshot policy configured in Amazon Data Lifecycle Manager (DLM)

<img src="./assets/03-ebs-snapshot-policy.webp" alt="Amazon DLM console showing configured automated snapshot policy" width="100%">

> [!IMPORTANT]
> Instance and volume identifiers were masked following security best practices. The full reference script is available at [src/mount-ebs.sh](./src/mount-ebs.sh).

---

## 💡 Key Learnings

- **Decoupled compute and storage:** Keeping application data off the root volume allows replacing or resizing EC2 instances while preserving data integrity on the secondary EBS volume.
- **Safe `mkfs` and `/etc/fstab` practices:** Always check `lsblk` and `file -s` before formatting, and persist mounts via **UUID** with `nofail` so missing volumes cannot stall OS boot.
- **Incremental snapshots optimize cost:** EBS Snapshots store only changed blocks in Amazon S3 since the prior snapshot, reducing storage spend while supporting full point-in-time recovery.

---

## 💰 Cost Awareness & Cleanup

| Resource | Free Tier? | Estimated Cost |
| --- | --- | --- |
| EC2 (`t3.micro`) | ✅ 750h/mo (12 months) | $0.00 |
| EBS (`gp3`, 8–10 GB) | ✅ 30 GB/mo | $0.00 |
| EBS Snapshots | ✅ 1 GB/mo free | $0.00 |
| **Estimated Total** | | **$0.00** |

**Teardown checklist:**

1. Delete the **Data Lifecycle Manager (DLM)** snapshot policy.
2. Delete generated **EBS Snapshots**.
3. Terminate the **EC2** instance and delete the detached secondary **EBS volume**.

---

## 🔗 References

- [Amazon EBS Volumes User Guide](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volumes.html)
- [Make an Amazon EBS Volume Available for Use on Linux](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-using-volumes.html)
- [Automate Backups with Amazon Data Lifecycle Manager](https://docs.aws.amazon.com/ebs/latest/userguide/snapshot-lifecycle.html)
- [Amazon EBS Encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html)

---

## 🏷️ Competencies Demonstrated

`EBS` `Linux CLI` `ext4` `mount` `fstab` `Data Lifecycle Manager` `Snapshots` `Disaster Recovery` `🟡 Intermediate`

---

[← Back to Index](../../../README-en.md)
