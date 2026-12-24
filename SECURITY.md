# Security Policy

## Scope

This repository is an educational and architectural AWS hands-on portfolio containing reference scripts, IAM/resource policy templates, Infrastructure as Code (Terraform), and technical documentation.

All AWS account IDs (`123456789012`), ARNs, endpoints, and identifiers present in code or documentation are intentionally sanitized placeholders.

## Supported Versions

Security fixes and dependency/workflow updates are maintained exclusively on the `main` branch and the latest semantic release (`v1.x`).

| Version | Supported |
| ------- | --------- |
| `main` / latest `v1.x` | :white_check_mark: |
| Older snapshots | :x: |

## Reporting a Vulnerability or Credential Exposure

If you discover any of the following in this repository:

- Exposed credentials, tokens, real AWS Account IDs, or private endpoints;
- Security flaws in reference scripts, IAM policies, Terraform modules, or GitHub Actions workflows;
- Supply-chain or dependency vulnerabilities;

**Please do not open a public Issue.** Instead, use **GitHub Private Vulnerability Reporting**:

1. Navigate to the **Security** tab of this repository.
2. Click **Advisories** → **Report a vulnerability**.
3. Provide a clear description, affected file paths, and reproduction steps.

### Response Targets

- **Initial acknowledgment:** within 48 hours.
- **Triage & remediation plan:** within 5 business days (immediate revocation/remediation for any credential leak).

## Automated DevSecOps Controls

This repository enforces defense-in-depth controls automatically via GitHub and CI/CD:

- **GitHub Secret Scanning** with **Push Protection** and validity checks enabled.
- **Gitleaks + AWS Leak Guard** across full git history and pull requests.
- **SAST & Linters:** CodeQL (Python, JavaScript, GitHub Actions), Bandit (SARIF), Ruff, ShellCheck, ESLint.
- **Workflow Supply-Chain Hardening:** Full 40-char commit SHA pinning, least-privilege `permissions: {}`, `actionlint`, `zizmor`, and OpenSSF Scorecard.
- **IaC Security:** Terraform validation, TFLint, Checkov, and Trivy misconfiguration scanning (SARIF).
- **Dependency Automation:** Weekly Dependabot updates for GitHub Actions, Python, and Terraform.
