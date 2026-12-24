<div align="center">
  <img src="./assets/banner.webp" alt="AWS Cloud Labs Portfolio Banner" width="100%" />

  <br />

  ![Labs](https://img.shields.io/badge/labs-35-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
  ![Domains](https://img.shields.io/badge/domains-7-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
  ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
  ![Terraform](https://img.shields.io/badge/Terraform-844FBA?style=flat-square&logo=terraform&logoColor=white)
  ![Bash](https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white)
  ![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)
  [![DevSecOps CI](https://img.shields.io/github/actions/workflow/status/caiocesarti/AWS-Labs/ci-security-quality.yml?branch=main&style=flat-square&logo=githubactions&logoColor=white&label=DevSecOps%20CI)](https://github.com/caiocesarti/AWS-Labs/actions/workflows/ci-security-quality.yml)
  [![CodeQL](https://img.shields.io/github/actions/workflow/status/caiocesarti/AWS-Labs/codeql.yml?branch=main&style=flat-square&logo=github&label=CodeQL)](https://github.com/caiocesarti/AWS-Labs/actions/workflows/codeql.yml)
  [![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/caiocesarti/AWS-Labs/badge?style=flat-square)](https://scorecard.dev/viewer/?uri=github.com/caiocesarti/AWS-Labs)

  <p>
    <a href="./README-en.md">🇺🇸 English</a> &nbsp;|&nbsp;
    <a href="./README.md">🇧🇷 Português</a>
  </p>
</div>

---

## Sobre

Portfólio técnico de **Engenharia Cloud e DevSecOps na AWS**, com **35 laboratórios práticos** distribuídos em **7 domínios**, documentação bilíngue (PT/EN) padronizada, decisões explícitas de **Segurança & Well-Architected**, scripts endurecidos, módulos de **Infrastructure as Code (Terraform)** em [iac/](./iac/) e esteira **DevSecOps CI/CD** rígida.

---

## Domínios Cobertos

| Domínio | Labs | Principais Serviços & Tecnologias |
| --- | :---: | --- |
| ⚡ Serverless | 8 | Lambda, API Gateway, SNS, SQS, DLQ, EventBridge, Step Functions, WAF, Cognito |
| 🔒 Segurança & Compliance | 9 | IAM, STS, KMS, CloudWatch, CloudTrail, SSM, Athena, Config, Incident Response |
| 🌐 Rede & Entrega | 4 | VPC, CloudFront, API Gateway, VPC Lattice, ALB, ECS, WAF |
| 📦 Storage | 4 | S3, EBS, Bucket Policy, Lifecycle, Pre-signed URLs, DLM |
| 🗄️ Database | 3 | DynamoDB, LSI, GSI, Boto3, Serverless CRUD |
| 🖥️ Compute | 4 | EC2, CloudShell, Elastic Beanstalk, Auto Scaling, ALB, IMDSv2 |
| 🤖 Generative AI | 3 | Amazon Bedrock, Prompt Management, Amazon Quick, Spaces, Chat Agents, Flows |

---

## Catálogo de Laboratórios

<details>
<summary><b>⚡ Serverless</b> (8 Labs)</summary>
<br>

- **01. [Introdução ao AWS Lambda](./labs/6-serverless/01-lambda-introduction/)** | `🔴 Avançado`
  > Redimensionamento automático de imagens com Triggers S3 e isolamento de `/tmp`

- **02. [Lambda Aliases + API Gateway](./labs/6-serverless/02-lambda-api-gateway/)** | `🟡 Intermediário`
  > Isolamento de estágios `dev`/`prod` com versões imutáveis, aliases e Stage Variables

- **03. [Automação FinOps: Lambda + EventBridge](./labs/6-serverless/03-lambda-eventbridge/)** | `🔴 Avançado`
  > Desligamento agendado de EC2 com filtro por tag (`AutoShutdown=true`), `DRY_RUN` e IAM ABAC

- **04. [Full-Stack Serverless: Lambda + S3 + API Gateway](./labs/6-serverless/04-lambda-s3-game/)** | `🟡 Intermediário`
  > Aplicação web serverless ponta a ponta com backend Python seguro e frontend S3

- **05. [Mensageria Resiliente: SNS + SQS + DLQ](./labs/6-serverless/05-sns-sqs-dlq/)** | `🟡 Intermediário`
  > Pub/Sub assíncrono com isolamento de falhas via Dead-Letter Queue e políticas anti-Confused Deputy

- **06. [Arquitetura Fan-Out: SNS → SQS + Lambda](./labs/6-serverless/06-sns-sqs-fanout/)** | `🔴 Avançado`
  > Topologia fan-out desacoplada com filtros de mensagem por atributo (`EventType`, `TransactionValue`)

- **07. [S3 Event Notifications com SNS e SQS](./labs/6-serverless/07-s3-sns-sqs-events/)** | `🔴 Avançado`
  > Auditoria orientada a eventos nativos de bucket com políticas `2012-10-17` e `aws:SourceAccount`

- **08. [AWS Serverless Demonstrated (Exam Lab)](./labs/6-serverless/08-aws-serverless-demonstrated/)** | `🔴 Avançado`
  > Exame prático: e-commerce serverless com Step Functions, Cognito, WAF, VPC e CodePipeline

</details>

<details>
<summary><b>🔒 Segurança, Identidade e Compliance</b> (9 Labs)</summary>
<br>

- **01. [Introdução ao AWS IAM](./labs/5-security-identity-compliance/01-iam-introduction/)** | `🟢 Fundamental`
  > Gestão de usuários, grupos RBAC e políticas de menor privilégio (*Least Privilege*)

- **02. [AWS STS: Credenciais Temporárias](./labs/5-security-identity-compliance/02-aws-sts/)** | `🟢 Fundamental`
  > `AssumeRole` programático emitindo credenciais efêmeras via variáveis de ambiente

- **03. [IAM: Acesso Restrito ao S3 (ReadOnly)](./labs/5-security-identity-compliance/03-iam-s3-readonly/)** | `🟢 Fundamental`
  > Validação prática de menor privilégio e negação explícita com Managed Groups

- **04. [FinOps: Controle de Custos com AWS Budgets](./labs/5-security-identity-compliance/04-aws-budgets/)** | `🟢 Fundamental`
  > Governança financeira com alertas de gastos reais e projetados por threshold

- **05. [Observabilidade & Auditoria: CloudWatch + CloudTrail](./labs/5-security-identity-compliance/05-cloudwatch-cloudtrail/)** | `🟡 Intermediário`
  > Monitoramento de carga em EC2 com alarmes SNS e trilha imutável de chamadas de API

- **06. [Gestão de Segredos: SSM Parameter Store + KMS](./labs/5-security-identity-compliance/06-ssm-parameter-store/)** | `🟡 Intermediário`
  > Armazenamento seguro de parâmetros `SecureString` criptografados com AWS KMS

- **07. [Auditoria Básica de Ambiente AWS](./labs/5-security-identity-compliance/07-aws-basic-audit/)** | `🟡 Intermediário`
  > Revisão de postura de IAM, perímetro de rede VPC e logs de auditoria no CloudTrail/S3

- **08. [AWS KMS: Gestão de Chaves Criptográficas](./labs/5-security-identity-compliance/08-aws-kms-introduction/)** | `🟡 Intermediário`
  > Ciclo de vida de CMKs simétricas, Key Policies, SSE-KMS no S3 e auditoria CloudTrail

- **09. [AWS Incident Response Demonstrated (Exam Lab)](./labs/5-security-identity-compliance/09-aws-incident-response-demonstrated/)** | `🔴 Avançado`
  > Exame prático: forense via CloudTrail + Athena, contenção com NACLs, IMDSv2, SSM e AWS Config

</details>

<details>
<summary><b>🌐 Rede e Entrega de Conteúdo</b> (4 Labs)</summary>
<br>

- **01. [Introdução ao Amazon VPC](./labs/4-network-and-content-delivery/01-vpc-introduction/)** | `🟢 Fundamental`
  > Arquitetura Multi-AZ com subnets públicas/privadas, NAT Gateway, Internet Gateway e Route Tables

- **02. [Introdução ao Amazon CloudFront](./labs/4-network-and-content-delivery/02-cloudfront-introduction/)** | `🟢 Fundamental`
  > Distribuição global de conteúdo (CDN) via Edge Locations com origem S3

- **03. [Introdução ao Amazon API Gateway](./labs/4-network-and-content-delivery/03-api-gateway-introduction/)** | `🟢 Fundamental`
  > Microsserviço serverless REST integrado a AWS Lambda (Node.js ESM) e CloudWatch Logs

- **04. [AWS Application Networking Demonstrated (Exam Lab)](./labs/4-network-and-content-delivery/04-aws-application-networking-demonstrated/)** | `🔴 Avançado`
  > Exame prático: service mesh L7 com VPC Lattice, ECS, ALB, API Gateway, WAF e CloudFront

</details>

<details>
<summary><b>📦 Storage</b> (4 Labs)</summary>
<br>

- **01. [Amazon S3: Políticas de Bucket e Versionamento](./labs/2-storage/01-s3-introduction/)** | `🟡 Intermediário`
  > Bucket Policies TLS-only, Block Public Access (BPA), acesso via SSM e recuperação de versões

- **02. [Amazon S3: Lifecycle e Server Access Logging](./labs/2-storage/02-s3-advanced-management/)** | `🟢 Fundamental`
  > Governança FinOps (Standard → IA → Glacier), auditoria segregada de logs e Pre-signed URLs

- **03. [Amazon S3: BPA, Recuperação de Versões e Pre-signed URLs (60s)](./labs/2-storage/03-s3-basic-advanced/)** | `🟢 Fundamental`
  > Fechamento perimetral, testes de sobrescrita e validação de expiração HTTP 200 → 403

- **04. [Amazon EBS: Volumes `gp3`, Montagem Linux e DLM](./labs/2-storage/04-ebs-mount-snapshots/)** | `🟡 Intermediário`
  > Desacoplamento de dados com `ext4`, persistência por UUID (`/etc/fstab`) e Auto-Snapshots

</details>

<details>
<summary><b>🗄️ Database</b> (3 Labs)</summary>
<br>

- **01. [Introdução ao Amazon DynamoDB](./labs/3-database/01-amazon-dynamodb-introduction/)** | `🟢 Fundamental`
  > Modelagem NoSQL de Partition Key/Sort Key e análise prática de Query vs. Scan

- **02. [DynamoDB Serverless CRUD: API Gateway + Lambda](./labs/3-database/02-dynamodb-lambda-crud/)** | `🟡 Intermediário`
  > API REST em Python/Boto3 com escrita condicional, paginação e frontend anti-XSS

- **03. [DynamoDB: Índices Secundários Locais (LSI) e Globais (GSI)](./labs/3-database/03-dynamodb-lsi-gsi/)** | `🟡 Intermediário`
  > Otimização de padrões de acesso (11,54% Scan → 100% Query) e carga em lote via CloudShell

</details>

<details>
<summary><b>🖥️ Compute</b> (4 Labs)</summary>
<br>

- **01. [Introdução ao Amazon EC2](./labs/1-compute/01-ec2-introduction/)** | `🟢 Fundamental`
  > Ciclo de vida completo: User Data, Termination Protection, diagnóstico OOB e Resize vertical

- **02. [Amazon EC2 via Console e AWS CloudShell](./labs/1-compute/02-ec2-console-cloudshell/)** | `🟢 Fundamental`
  > Provisionamento automatizado via AWS CLI com AMI dinâmica (SSM), IMDSv2 e EBS criptografado

- **03. [AWS Elastic Beanstalk (PaaS)](./labs/1-compute/03-elastic-beanstalk/)** | `🟢 Fundamental`
  > Implantação gerenciada de aplicação web com segregação entre Service Role e Instance Profile

- **04. [EC2 Auto Scaling + Application Load Balancer (ALB)](./labs/1-compute/04-auto-scaling-alb/)** | `🟡 Intermediário`
  > Alta disponibilidade Multi-AZ com Launch Template versionado, IMDSv2, ASG e Health Checks

</details>

<details>
<summary><b>🤖 Generative AI</b> (3 Labs)</summary>
<br>

- **01. [Agente de RH com Amazon Quick](./labs/7-generative-ai/01-quicksight-hr-agent/)** | `🟢 Fundamental`
  > Espaços, Chat Agents, Agent Builder e governança RBAC em duas camadas para RH

- **02. [Pesquisando e Criando Fluxos com Amazon Quick](./labs/7-generative-ai/02-quicksight-flows/)** | `🟡 Intermediário`
  > Quick Research, automação com Flows e conectores OpenAPI para onboarding corporativo

- **03. [Explorando os Playgrounds do Amazon Bedrock](./labs/7-generative-ai/03-amazon-bedrock-playgrounds/)** | `🟢 Fundamental`
  > Avaliação paralela de LLMs (Compare Mode), hiperparâmetros e Prompt Management versionado

</details>

---

## Infrastructure as Code (`/iac`)

Módulos **Terraform** de referência endurecidos para produção e validados continuamente no CI (`terraform validate`, `TFLint`, `Trivy` e `Checkov`):

| Módulo | Descrição |
| --- | --- |
| [`iac/vpc-multi-az`](./iac/vpc-multi-az/) | VPC Multi-AZ, Default SG bloqueado, NAT Gateway, S3 Gateway Endpoint e VPC Flow Logs com KMS |
| [`iac/s3-secure-governance`](./iac/s3-secure-governance/) | S3 com BPA total, Versionamento, SSE-KMS CMK, Access Logs segregados, TLS-only e Lifecycle FinOps |
| [`iac/lambda-eventbridge-finops`](./iac/lambda-eventbridge-finops/) | EC2 Auto-Shutdown tag-scoped (`AutoShutdown=true`), `DRY_RUN`, SQS DLQ + KMS, X-Ray e IAM ABAC |
| [`iac/kms-ssm-secrets`](./iac/kms-ssm-secrets/) | KMS CMK com rotação automática + SSM `SecureString` + IAM Policy restrita com `kms:ViaService` |

Veja a documentação completa em [iac/README.md](./iac/README.md).

---

## Práticas DevSecOps & Governança

Este repositório aplica controles automatizados de engenharia sênior em todo PR e push:

- **Supply-Chain Hardening:** 100% das GitHub Actions pinadas em **commit SHA completo (40 hex)**, `permissions: {}` com menor privilégio por job, `persist-credentials: false`, `step-security/harden-runner`, `actionlint`, `zizmor`, **Dependabot** semanal e **OpenSSF Scorecard**.
- **Secrets & SAST:** GitHub Secret Scanning + Push Protection, **Gitleaks**, **AWS Leak Guard**, **CodeQL** (Python, JavaScript, Actions), **Ruff**, **Bandit (SARIF)** e **ShellCheck**.
- **IaC Security:** `terraform fmt/validate`, **TFLint**, **Trivy Config (SARIF)** e **Checkov (SARIF)**.
- **Governança de Documentação:** [scripts/validate_repo.py](./scripts/validate_repo.py) verifica deterministamente paridade PT/EN, contrato canônico de seções, acessibilidade (`alt`), assets `.webp` (≤ 500 KB), zero órfãos, `markdownlint-cli2` e **Lychee** link checker.

---

## Estrutura do Repositório

```text
AWS-Labs/
├── .github/                  # Workflows DevSecOps, Dependabot, CODEOWNERS, Templates
├── assets/                   # Banner otimizado (.webp) e Social Preview (OpenGraph)
├── iac/                      # Módulos Terraform endurecidos e validados no CI
├── labs/<domain>/<nn-lab>/   # 35 laboratórios (README.md, README-en.md, src/, assets/)
├── scripts/                  # Validador determinístico de governança (validate_repo.py)
├── CHANGELOG.md              # Histórico SemVer (Keep a Changelog)
└── SECURITY.md               # Política de segurança e reporte privado
```

---

## Autor

**Caio Cesar** — Engenheiro Cloud & DevSecOps · Graduado em TI · AWS re/Start Graduate  
**Certificações AWS:** `CLF-C02` · `DVA-C02` · `SAA-C03` · `AIF-C01`

[![LinkedIn](https://img.shields.io/badge/LinkedIn-caiocesardev-0A66C2?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/caiocesardev/)
[![GitHub](https://img.shields.io/badge/GitHub-caiocesarti-181717?style=flat-square&logo=github)](https://github.com/caiocesarti)
[![Blog](https://img.shields.io/badge/Blog-labs.caiocesar.tec.br-FF9900?style=flat-square&logo=amazonaws&logoColor=white)](https://labs.caiocesar.tec.br)
