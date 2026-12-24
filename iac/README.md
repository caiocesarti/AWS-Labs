<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# 🏗️ Infrastructure as Code (Terraform)

Este diretório contém módulos **Terraform** de referência que traduzem arquiteturas-chave dos laboratórios deste repositório para **IaC endurecido para produção**, aplicando os pilares de Segurança e FinOps do **AWS Well-Architected Framework**.

Todos os módulos são validados automaticamente no pipeline DevSecOps (`terraform fmt`, `terraform validate`, `TFLint`, `Trivy Config` e `Checkov`).

## Módulos Disponíveis

| Módulo | Domínio / Lab Relacionado | Controles de Segurança Aplicados |
| --- | --- | --- |
| [vpc-multi-az](./vpc-multi-az/) | Rede (`01-vpc-introduction`) | Subnets públicas/privadas Multi-AZ, `map_public_ip_on_launch = false`, Default SG bloqueado, VPC Flow Logs com KMS CMK (365 dias), S3 Gateway Endpoint |
| [s3-secure-governance](./s3-secure-governance/) | Storage (`01`, `02`, `03` S3) | Block Public Access total, Versionamento, SSE-KMS (CMK com rotação automática + Bucket Key), Server Access Logging segregado, TLS-only Policy, Lifecycle FinOps + Abort Multipart |
| [lambda-eventbridge-finops](./lambda-eventbridge-finops/) | Serverless (`03-lambda-eventbridge`) | Reutiliza `src/lambda_function.py`, `DRY_RUN=true` + `ACTION=stop` por padrão, IAM restrito por `aws:ResourceTag/AutoShutdown`, SQS DLQ + Logs + Env criptografados com KMS, X-Ray ativo, `reserved_concurrent_executions` |
| [kms-ssm-secrets](./kms-ssm-secrets/) | Segurança (`06-ssm-parameter-store`, `08-aws-kms-introduction`) | KMS CMK com rotação anual + separação Key Admin/User na Key Policy, SSM `SecureString` criptografado, IAM Policy com `kms:ViaService` |

## Como Validar Localmente

```bash
# Formatação e validação estática (sem credenciais AWS)
terraform fmt -check -recursive iac/

for dir in iac/*/; do
  terraform -chdir="${dir}" init -backend=false
  terraform -chdir="${dir}" validate
done
```

> [!IMPORTANT]
> Os módulos utilizam backend local por padrão para facilidade de estudo. Em ambientes corporativos, configure um **Remote State Backend** no Amazon S3 com criptografia KMS, versionamento e Native State Locking (`use_lockfile = true`).

---

[← Voltar ao índice](../README.md)
