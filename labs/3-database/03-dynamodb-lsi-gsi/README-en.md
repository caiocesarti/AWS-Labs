<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 03 — DynamoDB: Local Secondary Indexes (LSI) & Global Secondary Indexes (GSI)

![Domain](https://img.shields.io/badge/Domain-Database-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Intermediate-F59E0B?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%2B%20CLI-232F3E?style=flat-square)

## 🚀 Summary

Hands-on **Amazon DynamoDB** data modeling and query optimization lab comparing full-table **Scans** against indexed **Queries**. The lab defines a **Local Secondary Index (LSI)** at table creation, adds a decoupled **Global Secondary Index (GSI)** for cross-partition analytics, and bulk-loads test data via **AWS CloudShell** using `batch-write-item`.

---

## 💼 Real-World Use Case

- **Industry:** E-commerce / Logistics
- **Problem:** An order-tracking table uses `UserID` (Partition Key) and `OrderDate` (Sort Key). Fetching a customer's history is fast, but finance teams need global reports filtering all `"Delivered"` orders above a minimum amount across every customer. Without secondary indexes, the application resorts to a `Scan` across millions of records, burning Read Capacity Units (RCUs) and causing throttling.
- **Solution:** Design secondary indexes directly around access patterns: attach an **LSI** to sort a customer's orders by `Status`, and provision a **GSI** with `Status` as the new Partition Key and `TotalValue` as Sort Key so finance queries run as targeted, high-efficiency `Query` operations.

---

## 🎯 Learning Objectives

- Design a composite primary key (**Partition Key + Sort Key**) in **Amazon DynamoDB**.
- Define a **Local Secondary Index (LSI)** at table creation sharing the base Partition Key with an alternate Sort Key.
- Provision a **Global Secondary Index (GSI)** with an independent Partition Key and Sort Key for cross-partition queries.
- Measure RCU consumption and item-scan efficiency comparing **Scan** versus **Query**.
- Ingest structured JSON records programmatically using `aws dynamodb batch-write-item` in **AWS CloudShell**.

---

## 🛠️ AWS Services Used

| Service | Role in Lab |
| --- | --- |
| **Amazon DynamoDB** | Managed NoSQL database hosting the base table, LSI, and asynchronous GSI projections. |
| **AWS CloudShell** | Authenticated browser shell executing `batch-write-item` bulk ingestion via AWS CLI. |

---

## 🏗️ Solution Architecture

<div align="center">
  <img src="./assets/architecture-dynamodb-lsi-gsi.drawio.webp" alt="DynamoDB architecture comparing base table, Local Secondary Index (LSI), and Global Secondary Index (GSI)" width="700">
</div>

---

## 🔒 Security & Well-Architected

- **Controls implemented in this lab:**
  - Eliminating `Scan` operations in favor of `Query` on LSI/GSI protects throughput capacity, latency, and FinOps predictability at scale.
  - Bulk ingestion runs inside authenticated **AWS CloudShell** sessions with no local static AWS credentials saved on developer workstations.
- **Production Hardening:**
  - Choose minimal **Projection Types** (`KEYS_ONLY` or `INCLUDE`) on GSIs to reduce duplicated storage and write amplification costs.
  - Enable **Point-in-Time Recovery (PITR)**, **KMS Customer Managed Keys**, and IAM fine-grained access control (`dynamodb:LeadingKeys`) for multi-tenant isolation.
  - Monitor GSI write throttling (`WriteThrottleEvents`), as backpressure on a GSI can throttle writes to the base table.

---

## 🖥️ Lab Steps

### 1. 📋 Table Creation with Composite Key & LSI

- **Action:** Created the orders table with `UserID` (PK) and `OrderDate` (SK), and defined `LSI-OrderStatus` during table creation (required because LSIs cannot be added retroactively).

### 2. 🗄️ Batch Ingestion via AWS CloudShell

- **Action:** Loaded 25 order items from [src/pedidos_import.json](./src/pedidos_import.json) via `aws dynamodb batch-write-item`, verifying `UnprocessedItems: {}`.

### 3. 🔍 Benchmark: Scan vs. Query Efficiency

- **Scan:** Filtering for a single customer via `Scan` read every item in the table, yielding **11.54% read efficiency**.
- **Query:** Issuing a targeted `Query` against `UserID` achieved **100% read efficiency**, reading only matching items.

### 4. 🔗 Cross-Partition Queries with GSI

- **Action:** Added a **GSI** with Partition Key `Status` and Sort Key `TotalValue`, then ran a `Query` for `Status = "Delivered"` and `TotalValue > 60` without scanning unrelated partitions.

---

## 📸 Execution Evidence

<details>
<summary><b>📸 Expand all 12 execution screenshots</b></summary>

### 1. Table creation configuring `UserID` (PK) and `OrderDate` (SK)

<img src="./assets/01-create-table-principal.webp" alt="DynamoDB console configuring base table Partition Key and Sort Key" width="100%">

### 2. Local Secondary Index (LSI) defined on `Status`

<img src="./assets/02-create-lsi-index.webp" alt="DynamoDB Local Secondary Index configuration on Status attribute" width="100%">

### 3. Manual item creation validating attribute schema

<img src="./assets/03-create-manual-item.webp" alt="DynamoDB item editor creating a sample order record" width="100%">

### 4. AWS CloudShell prepared for batch ingestion

<img src="./assets/04-open-cloudshell.webp" alt="AWS CloudShell session uploading JSON payload for DynamoDB" width="100%">

### 5. Bulk ingestion via `aws dynamodb batch-write-item`

<img src="./assets/05-batch-write-item-cli.webp" alt="AWS CLI batch-write-item command succeeding with empty UnprocessedItems" width="100%">

### 6. Imported records visible in DynamoDB Explore Items

<img src="./assets/06-items-returned-gui.webp" alt="DynamoDB Explore Items view listing imported order records" width="100%">

### 7. Inefficient `Scan` operation consuming excess RCUs

<img src="./assets/07-scan-operation-inefficient.webp" alt="DynamoDB Scan execution showing low read efficiency across full table" width="100%">

### 8. Targeted `Query` achieving 100% read efficiency

<img src="./assets/08-query-operation-efficient.webp" alt="DynamoDB Query execution achieving 100 percent read efficiency" width="100%">

### 9. Querying the Local Secondary Index (LSI) by `Status`

<img src="./assets/09-query-lsi-index.webp" alt="DynamoDB Query against Local Secondary Index filtering by order Status" width="100%">

### 10. Provisioning the Global Secondary Index (GSI)

<img src="./assets/10-create-gsi-index.webp" alt="DynamoDB console creating Global Secondary Index with Status and TotalValue" width="100%">

### 11. Cross-partition GSI Query (`Status = Delivered`, `TotalValue > 60`)

<img src="./assets/11-query-gsi-index.webp" alt="DynamoDB GSI Query returning filtered delivered orders above threshold" width="100%">

### 12. Table summary displaying base table, LSI, and GSI status

<img src="./assets/12-table-summary-dynamodb.webp" alt="DynamoDB table summary showing active LSI and GSI indexes" width="100%">

</details>

> [!IMPORTANT]
> Account identifiers were redacted on screenshots. The batch-import dataset is available in [src/pedidos_import.json](./src/pedidos_import.json).

---

## 💡 Key Learnings

- **Avoid `Scan` in production hot paths:** `Scan` reads every item in the table before applying `FilterExpression`, burning RCUs linearly with table size.
- **LSI immutability & 10 GB partition limit:** LSIs must be declared at table creation, share the base Partition Key, and enforce a 10 GB item-collection limit per partition key value.
- **GSI flexibility and eventual consistency:** GSIs can be added or removed at any time with an independent key schema and throughput, updating asynchronously (eventually consistent reads only).

---

## 💰 Cost Awareness & Cleanup

| Resource | Free Tier? | Estimated Cost |
| --- | --- | --- |
| DynamoDB (On-Demand + LSI/GSI) | ✅ 25 GB storage (always free) | $0.00 |
| AWS CloudShell | ✅ Free (within storage/usage limits) | $0.00 |
| **Estimated Total** | | **$0.00** |

**Teardown checklist:**

1. Delete the **DynamoDB** table (automatically removes associated LSI and GSI indexes).
2. Remove temporary JSON files from your **AWS CloudShell** home directory.

---

## 🔗 References

- [Improving Data Access with Secondary Indexes — Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SecondaryIndexes.html)
- [Local Secondary Indexes (LSI)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LSI.html)
- [Using Global Secondary Indexes (GSI)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GSI.html)
- [Best Practices for Querying and Scanning Data](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-query-scan.html)

---

## 🏷️ Competencies Demonstrated

`DynamoDB` `LSI` `GSI` `Query vs Scan` `Performance Tuning` `CloudShell` `AWS CLI` `Data Modeling` `🟡 Intermediate`

---

[← Back to Index](../../../README-en.md)
