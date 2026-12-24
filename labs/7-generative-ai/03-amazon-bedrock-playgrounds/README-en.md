<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 03 — Exploring Amazon Bedrock Playgrounds

![Domain](https://img.shields.io/badge/Domain-Generative%20AI-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Foundational-22C55E?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On-232F3E?style=flat-square)

## 🚀 Summary

Hands-on evaluation of Foundation Models (FMs) using **Amazon Bedrock Playgrounds**. The lab covers inference hyperparameter tuning (`Temperature`, `Top P`, `Top K`, `Max Tokens`), side-by-side model evaluation via **Compare Mode**, and authoring, parameterizing (`{{product}}`), and publishing immutable prompt versions with **Bedrock Prompt Management**.

---

## 💼 Real-World Use Case

- **Industry:** Customer Service / Generative AI
- **Problem:** A product team wants to select the optimal LLM for a customer-support chat assistant balancing accuracy, latency, and cost per million tokens, without a repeatable method to benchmark models or version prompts safely.
- **Solution:** Use **Amazon Bedrock** as a centralized evaluation platform: compare models side by side in *Compare Mode*, calibrate determinism/creativity hyperparameters, and decouple prompt lifecycles from application deployments via immutable **Prompt Management** versions.

---

## 🎯 Learning Objectives

- Evaluate Foundation Models interactively in **Amazon Bedrock Playgrounds**.
- Tune inference hyperparameters (`Temperature`, `Top P`, `Top K`, `Maximum output tokens`).
- Benchmark multiple LLMs side by side using **Compare Mode**.
- Build reusable prompt templates with dynamic variables (`{{product}}`) in **Prompt Builder**.
- Publish immutable prompt versions ready for programmatic invocation via AWS SDK/API.

---

## 🛠️ AWS Services Used

| Service | Role in Lab |
| --- | --- |
| **Amazon Bedrock** | Managed platform to access, evaluate, and benchmark Foundation Models (FMs). |
| **Bedrock Prompt Management** | Centralized authoring, variable parameterization, and immutable versioning of prompts. |

---

## 🏗️ Solution Architecture

<div align="center">
  <img src="./assets/01-architecture.webp" alt="Amazon Bedrock model evaluation and prompt management architecture" width="750">
</div>

The workflow centralizes experimentation and prompt governance inside **Amazon Bedrock**:

1. **Explore & Evaluate:** Interactive and parallel benchmarking of multiple Foundation Models in Playgrounds.
2. **Prompts & Versioning:** Parameterized prompt templates published as immutable versions decoupled from backend code.

---

## 🔒 Security & Well-Architected

- **Controls implemented in this lab:**
  - Prompts are published as immutable artifacts (*Version 1*), preventing silent runtime drift and supporting instant rollback.
  - Data sent to Amazon Bedrock is never used by AWS or model providers to train base models.
- **Production Hardening:**
  - Attach **Amazon Bedrock Guardrails** (PII redaction, denied topics, prompt-injection defense, and contextual grounding checks).
  - Enable **Model Invocation Logging** (CloudWatch Logs / KMS-encrypted S3), route traffic through **AWS PrivateLink (Interface VPC Endpoint)**, and scope IAM `bedrock:InvokeModel` strictly to approved model ARNs.

---

## 🖥️ Lab Steps

### 1. 🎛️ Playground & Hyperparameter Tuning

- **Action:** Explored the Chat Playground and tested how `Temperature`, `Top P`, `Top K`, and `Maximum output tokens` affect output determinism, creativity, and length.

### 2. ⚖️ Side-by-Side Benchmarking (Compare Mode)

- **Action:** Enabled *Compare Mode* and sent identical customer-service prompts simultaneously to two models (e.g., Amazon Nova 2 Lite and Meta Llama 3) to compare cohesion, formatting, and cost efficiency.

### 3. 🧩 Prompt Builder & Dynamic Variables

- **Action:** Built the `CustomerServiceDemo` prompt in *Prompt Management* with explicit system instructions and a `{{product}}` variable for dynamic reuse.

### 4. 📦 Testing & Publishing an Immutable Version

- **Action:** Tested the template passing `laptop` for `{{product}}`, validated the 5-turn conversation output, and published immutable **Version 1** ready for API consumption.

---

## 📸 Execution Evidence

<details>
<summary><b>📸 Expand all 8 execution screenshots</b></summary>

### 1. Amazon Bedrock Chat Playground session

<img src="./assets/02-playground.webp" alt="Amazon Bedrock Chat Playground generating a model response" width="100%">

### 2. Inference hyperparameter tuning panel (Temperature, Top P, Max Tokens)

<img src="./assets/03-hyperparameters.webp" alt="Amazon Bedrock Playground inference hyperparameter configuration panel" width="100%">

### 3. Side-by-side LLM comparison in Compare Mode

<img src="./assets/04-compare-mode.webp" alt="Amazon Bedrock Compare Mode showing side-by-side responses from two models" width="100%">

### 4. Authoring the prompt template in Prompt Management

<img src="./assets/05-prompt-management.webp" alt="Amazon Bedrock Prompt Management creating the CustomerServiceDemo prompt" width="100%">

### 5. Configuring the dynamic `{{product}}` variable in Prompt Builder

<img src="./assets/06-prompt-variables.webp" alt="Bedrock Prompt Builder configured with dynamic product variable" width="100%">

### 6. Parameterized prompt test with `laptop` input

<img src="./assets/07-prompt-test.webp" alt="Interactive prompt test run with variable value in Bedrock" width="100%">

### 7. Publishing immutable Version 1 in Prompt Management

<img src="./assets/08-prompt-version.webp" alt="Publishing immutable Version 1 in Amazon Bedrock Prompt Management" width="100%">

### 8. Final validated output on published Version 1

<img src="./assets/09-final-result.webp" alt="Final test output confirming active published Version 1 in Bedrock" width="100%">

</details>

> [!IMPORTANT]
> Account identifiers were masked on screenshots following security best practices.

---

## 💡 Key Learnings

- **Hyperparameters control determinism vs. creativity:** Tuning *Temperature* and *Top-P* measurably alters output reliability and is essential before production rollout.
- **Compare Mode drives AI FinOps ROI:** Side-by-side testing helps select lightweight, lower-latency models whenever frontier models are unnecessary.
- **Prompt Management as infrastructure:** Decoupling immutable prompt versions from backend code enables rapid iteration and safe rollbacks without redeployment.

---

## 💰 Cost Awareness & Cleanup

| Resource | Pricing Model | Estimate |
| --- | --- | --- |
| Amazon Bedrock (Playgrounds) | Pay-as-you-go per million input/output tokens | ~$0.05 – $0.50 |
| Prompt Management | Free to store/manage (pay only for inference) | $0.00 |
| **Estimated Total** | | **<$1.00** |

**Teardown checklist:**

1. Delete test prompts and versions in **Bedrock Prompt Management** (optional; no idle cost).
2. Confirm no **Provisioned Throughput** commitments are active in the account.

---

## 🔗 References

- [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
- [Inference Parameters for Foundation Models](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-parameters.html)
- [Prompt Management in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management.html)
- [Amazon Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html)
- [Blog Walkthrough: Exploring Amazon Bedrock Playgrounds](https://labs.caiocesar.tec.br/post/explorando-os-playgrounds-do-amazon-bedrock)

---

## 🏷️ Competencies Demonstrated

`Amazon Bedrock` `Generative AI` `LLM Evaluation` `Prompt Engineering` `Prompt Management` `Hyperparameters Tuning` `🟢 Foundational`

---

[← Back to Index](../../../README-en.md)
