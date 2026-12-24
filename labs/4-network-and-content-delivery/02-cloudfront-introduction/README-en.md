<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 02 — Introduction to Amazon CloudFront

![Domain](https://img.shields.io/badge/Domain-Network%20%26%20Delivery-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Foundational-22C55E?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On-232F3E?style=flat-square)

## 🚀 Summary

Full-scale implementation deploying a Global Content Delivery Network (CDN) using **Amazon CloudFront**. This lab explores deploying active *Edge Locations* dynamically eliminating transcontinental latency and securely masking an **Amazon S3** origin. I architected secure proxy integrations to limit S3 bucket reads entirely to the CloudFront distribution, optimizing static global media delivery.

---

## 💼 Real-World Use Case

- **Industry:** Digital News Portals / E-Commerce
- **Problem:** A high-traffic global E-commerce venture launches a massive "Black Friday" event containing heavy promotional media. Centralizing the media within a native `us-east-1` S3 origin fundamentally strains global delivery. Customers assessing the site from Tokyo or Sydney bridge trans-oceanic routing, dragging image load times beyond 6 seconds. This causes conversion loss and huge *Data Transfer Out* AWS costs.
- **Solution:** I integrated **Amazon CloudFront** functioning actively to mask the origin URL. Media payloads are cached locally worldwide pushing into *Edge Locations*. When Japanese users load the application, parallel routing intercepts the request, serving the cache with sub-10ms latency. The primary US bucket is only hit once. I securely constrained the bucket by deploying *Origin Access Control (OAC)* to permanently deny public internet access to the S3 URLs directly.

---

## 🎯 Learning Objectives

- Solidify essential static parameters provisioning immutable media host origin arrays effectively within **Amazon S3**.
- Orchestrate unique network bridges and distributed caching architectures using **CloudFront Distributions (Global CDN)**.
- Restrict logic boundaries by binding **Origin Access Control (OAC)** to fully lock public origin S3 files seamlessly.
- Instantiate algorithmic dynamic mappings manipulating unique bridging structural `*.cloudfront.net` URLs.
- Launch validation loop artifacts executing an HTML target locally to evaluate Edge low-latency performance natively.

---

## 🛠️ AWS Services Used

| Service | Task Role |
|---------|-----------|
| **Amazon CloudFront** | CDN edge router dynamically duplicating local data to serve content rapidly across continents. |
| **Amazon S3** | Static object base completely restricting access to solely host the underlying files safely. |
| **AWS Edge Locations** | Decentralized grid tracking globally caching loops explicitly near user endpoints. |

---

## 🏗️ Solution Architecture

<div align="center">
  <img src="./assets/Diagrama-CloudFront.webp" alt="Architectural Solution Flow" width="700">
</div>

*(This diagram highlights that the underlying S3 origin is only engaged once; all subsequent requests route to the Edge Location).*

---

## 🔒 Security & Well-Architected

- **Controls implemented in this lab:**
  - Global static delivery via **Edge Locations** with built-in volumetric DDoS mitigation (**AWS Shield Standard**).
  - Sanitized validation page [src/myimage.html](./src/myimage.html) using the `<YOUR_CLOUDFRONT_DOMAIN>` placeholder.
- **Production Hardening:**
  - Keep the origin S3 bucket completely private via **CloudFront Origin Access Control (OAC)** with an `aws:SourceArn` Bucket Policy condition.
  - Enforce `Redirect HTTP to HTTPS` (TLS 1.2/1.3+), attach a **Response Headers Policy** (HSTS, CSP, `X-Content-Type-Options`), and integrate **AWS WAF**.

---

## 🖥️ Lab Steps

### 1. 📋 Foundational Primary Array Provisioning (S3 Base Origin)

- **Action:** I orchestrated a fundamental rigid bucket dropping the root host media components.
- **Parametric Setup:** I configured physical regions mapping exact variables disabling public access completely.
- **Negative Deployment Verification:** I pushed a static `.jpg` string validating explicit Access Denied error panels forcefully rejecting direct internet fetches.

### 2. 🗄️ Transcontinental Edge Activation Arrays (CloudFront Generation)

- **Action:** I generated the external CDN array replicating the isolated source natively.
- **Logic Mapping Integration:** I mapped Target Origin parameters actively attaching the constrained internal AWS bucket successfully.
- **OAC Implementation Loop:** I forged and updated explicit "Origin Access Control" layers enforcing the S3 bucket policy securely. I explicitly discarded any direct URL bindings, proving CloudFront acts as securely shielded architecture bridging pure origin matrices effectively.

### 3. 🔍 E2E Endpoint Validation Tests

- **Action:** I generated a visual test validation code rendering images seamlessly.
- **HTML Cross-Validation:** I edited a local `myimage.html` embedding the target Invoke URL generated by CloudFront (`dXXX.cloudfront.net`).
- **Result:** I verified that the initial fetch retrieved the object effectively tracking the Cache Miss. Subsequent refreshes brought local cached parameters safely across Edge borders demonstrating imperceptible load speeds.

---

## 📸 Execution Evidence

### 1. Foundational S3 Origin: High-level tracking mapping the isolated core internal origin natively

<img src="./assets/S3-buckets-S3.webp" alt="Foundational S3 Origin: High-level tracking mapping the isolated core internal origin natively" width="100%">

### 2. Bucket Lockdown: Base element deployed operating strictly fully locked to the web globally

<img src="./assets/cfcaiocesar2026-S3-bucket-S3.webp" alt="Bucket Lockdown: Base element deployed operating strictly fully locked to the web globally" width="100%">

### 3. CDN Logic Integration: CloudFront framework operating actively dispatching isolated Domain APIs

<img src="./assets/Distributions-CloudFront-Global.webp" alt="CDN Logic Integration: CloudFront framework operating actively dispatching isolated Domain APIs" width="100%">

### 4. End-to-End Verification: Visual testing dynamically displaying the static test mapping safely via HTML

<img src="./assets/cloudfront-teste-myimage-html.webp" alt="End-to-End Verification: Visual testing dynamically displaying the static test mapping safely via HTML" width="100%">
> [!IMPORTANT]
> Unmasked network URLs underwent targeted deletions adhering completely to zero-trust privacy rules.
> HTML test artifacts natively sit contained within `/src/myimage.html`.

---

## 💡 Key Learnings

- **Strict Explicit Origin OAC Frameworks:** I learned that deploying isolated access layers completely overrides underlying core S3 perimeters perfectly. Malicious attempts to intercept the S3 file will fail. Only requests correctly processed through the Amazon CDN are dynamically answered by the secure bucket.
- **Asymptotic Stability Trajectories:** I documented that bridging Edge locations obliterates structural data transfer bottlenecks securely. After one Japanese customer accesses a media object, thousands of subsequent Asian queries will bounce locally, drastically reducing costs relative to constantly querying US datacenters explicitly.
- **Global Perimeter Reach:** I witnessed natively how simple static files mapped via CloudFront serve users worldwide behaving effectively identical to arrays hosted in physical servers located in their identical cities natively.

---

## 💰 Cost Awareness & Cleanup

| Resource | Free Tier? | Estimated Cost |
|----------|-----------|----------------|
| Amazon CloudFront Network Arrays | ✅ Comprehensive 1TB bounds + 10 Million invocations per month globally | $0.00/mo |
| Amazon S3 Background Arrays | ✅ Output tracking active parameters tracking 5GB free | $0.00/mo |
| **Total** | | **$0.00/mo** |

> ⚠️ Definitively eradicate target arrays effectively shutting down continuous billing safely. Execute the sequence actively selecting `Disable` across CloudFront and finally explicitly submitting `Delete` routines. Remove internal S3 objects subsequently intelligently cleanly.

**Teardown checklist:**

1. **Disable** the **CloudFront** distribution, wait for `Deployed` status, and delete it.
2. Empty and delete the origin **Amazon S3** bucket.

---

## 🔗 References

- [Amazon CloudFront Developer Guide](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html)
- [Restricting Access to an Amazon S3 Origin with OAC](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html)
- [Security Best Practices for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/security-best-practices.html)
- [Blog Walkthrough: Technical Deep Dive](https://labs.caiocesar.tec.br/post/introducao-ao-amazon-cloudfront)

---

## 🏷️ Competencies Demonstrated

`CloudFront` `Amazon CDN` `Edge Locations` `S3 Origin Validation (OAC)` `Data Transfer Scaling` `Global Architecture` `Website Security Perimeter` `🟢 Foundational`

---

[← Back to Index](../../../README-en.md)
