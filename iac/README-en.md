<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# 🏗️ Infrastructure as Code (Terraform)

This directory contains production-hardened **Terraform** reference modules that codify key AWS architectures from the hands-on labs following **AWS Well-Architected** Security and FinOps best practices.

Every module is continuously validated in CI via `terraform fmt`, `terraform validate`, `TFLint`, `Trivy Config`, and `Checkov`.

## Available Modules

| Module | Related Domain / Lab | Applied Security Controls |
| --- | --- | --- |
| [vpc-multi-az](./vpc-multi-az/) | Network (`01-vpc-introduction`) | Multi-AZ public/private subnets, `map_public_ip_on_launch = false`, locked-down Default SG, KMS-encrypted VPC Flow Logs (365-day retention), S3 Gateway Endpoint |
| [s3-secure-governance](./s3-secure-governance/) | Storage (`01`, `02`, `03` S3) | Full Block Public Access, Versioning, SSE-KMS (auto-rotating CMK + Bucket Key), segregated Server Access Logging, TLS-only Bucket Policy, FinOps Lifecycle + Abort Multipart |
| [lambda-eventbridge-finops](./lambda-eventbridge-finops/) | Serverless (`03-lambda-eventbridge`) | Packages `src/lambda_function.py`, safe defaults (`DRY_RUN=true`, `ACTION=stop`), IAM scoped by `aws:ResourceTag/AutoShutdown`, KMS-encrypted SQS DLQ/Logs/Env, X-Ray Active, `reserved_concurrent_executions` |
| [kms-ssm-secrets](./kms-ssm-secrets/) | Security (`06-ssm-parameter-store`, `08-aws-kms-introduction`) | Auto-rotating KMS CMK with Key Admin/User separation, encrypted SSM `SecureString`, least-privilege IAM policy constrained with `kms:ViaService` |

## Local Validation

```bash
# Format check and offline static validation (no AWS credentials required)
terraform fmt -check -recursive iac/

for dir in iac/*/; do
  terraform -chdir="${dir}" init -backend=false
  terraform -chdir="${dir}" validate
done
```

> [!IMPORTANT]
> Modules default to a local backend for learning convenience. For production environments, configure an encrypted, versioned Amazon S3 remote backend with native state locking (`use_lockfile = true`).

---

[← Back to Index](../README-en.md)
