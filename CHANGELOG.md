# Changelog

All notable changes to this repository are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.0] - 2026-12-24

### Security
- Enabled GitHub Secret Scanning, Push Protection, Validity Checks, Non-provider Patterns, Dependabot Security Updates, and Private Vulnerability Reporting.
- Added [SECURITY.md](./SECURITY.md), `.github/CODEOWNERS`, and `.github/dependabot.yml`.
- Hardened CI/CD with full 40-char commit SHA pinning, least-privilege `permissions: {}`, `persist-credentials: false`, CodeQL (Python, JavaScript, GitHub Actions), OpenSSF Scorecard, Bandit SARIF, Gitleaks + AWS Leak Guard, `actionlint`, `zizmor`, Checkov, and Trivy.
- Removed hardcoded live API Gateway endpoint and fixed DOM XSS vulnerability in `labs/3-database/02-dynamodb-lambda-crud/src/frontend/script.js`.
- Removed tracked Windows shortcut `.lnk` file from `labs/5-security-identity-compliance/05-cloudwatch-cloudtrail/assets/`.
- Hardened `labs/6-serverless/03-lambda-eventbridge` with mandatory tag-based filtering (`AutoShutdown=true`), `DRY_RUN` safeguard, and `aws:ResourceTag` IAM condition.
- Upgraded `labs/6-serverless/07-s3-sns-sqs-events/src/sns-policy.json` from `2008-10-17` to `2012-10-17` with `aws:SourceAccount` (Confused Deputy protection).
- Hardened EC2 shell scripts with `set -euo pipefail`, ShellCheck compliance, IMDSv2 (`HttpTokens=required`), and `blkid`/`/etc/fstab` guidance.

### Added
- Production-hardened Terraform reference modules under `/iac` (`vpc-multi-az`, `s3-secure-governance`, `lambda-eventbridge-finops`, `kms-ssm-secrets`) validated by Terraform, TFLint, Checkov, and Trivy.
- Deterministic repository governance gate (`scripts/validate_repo.py`), `.pre-commit-config.yaml`, `.markdownlint-cli2.jsonc`, `.gitleaks.toml`, and `.lychee.toml`.
- Dedicated `Security & Well-Architected` decisions section and official AWS `References` section across all 35 labs (70 bilingual READMEs).
- Mermaid architecture diagrams for all labs previously missing visual architecture diagrams.
- Structured GitHub Issue forms, Pull Request template, and `.github/release.yml` release categorization.

### Changed
- Standardized all 35 labs (70 READMEs PT/EN) to the canonical Senior/Staff README contract, fixing heading drift, accessibility (`alt` attributes on 100% of images), English grammar (`Execution Evidence`, `Foundational`), and older technical prose.
- Renamed `labs/7-generative-ai/03-explorando-playground-bedrock` to `labs/7-generative-ai/03-amazon-bedrock-playgrounds` for 100% English `kebab-case` consistency.
- Moved KMS key policy to `labs/5-security-identity-compliance/08-aws-kms-introduction/src/kms-key-policy.json` and removed duplicate SQS policy file in `labs/6-serverless/05-sns-sqs-dlq/src/`.
- Converted all PNG screenshots and banner to optimized `.webp` format (~75%+ asset footprint reduction) and removed 3 unused orphan images.
- Replaced direct-to-`main` `update-readme-stats.yml` bot push with deterministic CI catalog verification to enable strict GitHub Rulesets.
- Normalized text files to LF line endings per `.gitattributes`.

### Fixed
- Resolved broken CI link checks (404 links in Exam Lab references).
- Fixed orphan `</details>` tags and residual emoji inconsistencies in root `README.md` and `README-en.md`.
- Fixed path traversal and `/tmp` cleanup risk in `labs/6-serverless/01-lambda-introduction/src/index.py`.
- Fixed DynamoDB CRUD backend (`lambda_function.py`): environment variables, UTC timezone-aware timestamps, scan pagination, structured logging, and `ClientError` handling.
