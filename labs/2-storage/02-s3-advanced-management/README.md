<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 02 — Gerenciamento Avançado de Amazon S3: Lifecycle e Server Access Logging

![Domain](https://img.shields.io/badge/Domain-Storage-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Fundamental-22C55E?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On-232F3E?style=flat-square)

## 🚀 Resumo

Implementação de governança de dados, FinOps e auditoria no **Amazon S3**. O laboratório configura transições automatizadas de classes de armazenamento via **S3 Lifecycle Rules** (Standard → Standard-IA → Glacier → Expiration), ativa **Object Versioning**, estabelece trilha de auditoria segregada com **Server Access Logging** e demonstra acesso temporário controlado com **Pre-signed URLs** via AWS CLI.

---

## 💼 Caso de Uso Real

- **Indústria:** Saúde / Jurídico (Compliance e Auditoria)
- **Problema:** Um escritório de advocacia acumula centenas de terabytes de processos digitais no Amazon S3. Manter documentos antigos na classe *S3 Standard* gera custos elevados com dados raramente acessados, e não há trilha segregada dos acessos `GetObject`/`PutObject` para auditoria externa.
- **Solução:** Aplicar **S3 Lifecycle Rules** para migrar objetos automaticamente para classes mais econômicas (*Standard-IA* e *Glacier Flexible Retrieval*) com expiração programada, habilitar **Server Access Logging** gravando em um bucket de auditoria dedicado e usar **Pre-signed URLs** temporárias para compartilhamento pontual sem criar usuários IAM estáticos.

---

## 🎯 Objetivos de Aprendizado

- Habilitar **Object Versioning** como proteção contra sobrescritas e exclusões acidentais.
- Configurar **S3 Lifecycle Rules** aplicando FinOps com transições programadas (*Standard-IA*, *Glacier*) e expiração definitiva.
- Habilitar **Server Access Logging** com segregação de responsabilidades entre bucket de dados e bucket de logs.
- Gerar **Pre-signed URLs** via AWS CLI com expiração curta (300 segundos) para acesso temporário a objetos privados.

---

## 🛠️ Serviços AWS Utilizados

| Serviço | Papel no Lab |
| --- | --- |
| **Amazon S3** | Armazenamento de objetos versionados com segregação entre bucket de dados e bucket de logs. |
| **S3 Lifecycle** | Orquestração automática de transições de storage class e expiração de objetos/versões. |
| **S3 Server Access Logging** | Registro detalhado de requisições feitas ao bucket para auditoria e integração SIEM. |
| **AWS CLI** | Geração programática de Pre-signed URLs com assinatura SigV4 e TTL explícito. |

---

## 🏗️ Arquitetura da Solução

<div align="center">
  <img src="./assets/architecture-s3-advanced-management.webp" alt="Arquitetura de governança S3 com Versioning, Lifecycle, Server Access Logging e Pre-signed URL" width="700">
</div>

---

## 🔒 Segurança & Well-Architected

- **Controles aplicados no lab:**
  - Segregação de buckets: logs de acesso são gravados em um bucket separado (evitando loop infinito de gravação e protegendo a trilha de auditoria).
  - Pre-signed URLs eliminam a necessidade de abrir ACLs/políticas públicas ou provisionar credenciais IAM permanentes para auditores externos.
  - Política de Lifecycle reduz custo de armazenamento frio e controla o acúmulo de versões antigas.
- **Endurecimento para produção (Production Hardening):**
  - Enforçar **SSE-KMS (CMK)** com **S3 Bucket Keys**, **Block Public Access** em nível de conta e Bucket Policy com `Deny` para `aws:SecureTransport: false` (TLS obrigatório).
  - Adicionar regra `AbortIncompleteMultipartUpload` (7 dias) e expiração de versões não correntes (*noncurrent versions*) nas Lifecycle Rules.
  - Para compliance estrito (WORM), combinar com **S3 Object Lock** e **CloudTrail Data Events** — ver referência pronta em [iac/s3-secure-governance](../../../iac/s3-secure-governance/).

---

## 🖥️ Etapas do Laboratório

### 1. 🛡️ Criação dos Buckets e Ativação do Versionamento

- **Ação:** Criei dois buckets segregados: um bucket principal de dados e um bucket dedicado exclusivamente ao armazenamento de logs de acesso.
- **Configuração:** Ativei o **Bucket Versioning** no bucket principal e validei que exclusões simples criam *Delete Markers*, preservando o histórico recuperável do arquivo ([src/Lab9.txt](./src/Lab9.txt)).

### 2. 📉 FinOps Automatizado com Lifecycle Rules

- **Ação:** Configurei uma regra de ciclo de vida cobrindo todo o ciclo de retenção:
  - **Dia 30:** Transição automática para *S3 Standard-IA* (Infrequent Access).
  - **Dia 90:** Transição para *S3 Glacier Flexible Retrieval*.
  - **Dia 365:** Expiração definitiva do objeto conforme janela de retenção.

### 3. ⏱️ Acesso Temporário via Pre-signed URL

- **Ação:** Gerei uma URL assinada com validade de 5 minutos usando o AWS CLI:
  - `aws s3 presign s3://<bucket-name>/Lab9.txt --expires-in 300`
- **Validação:** O download funcionou durante a janela de 300 segundos e passou a retornar `AccessDenied` imediatamente após a expiração.

### 4. 🕵️ Auditoria com Server Access Logging

- **Ação:** Ativei o **Server Access Logging** no bucket principal apontando para o bucket de destino segregado com prefixo dedicado (`logs/`), preparando os registros para análise forense ou ingestão em SIEM.

---

## 📸 Evidências de Execução

### 1. Buckets criados com separação entre dados e logs de auditoria

<img src="./assets/01-s3-buckets-list.webp" alt="Lista de buckets S3 evidenciando separação entre bucket de dados e bucket de logs" width="100%">

### 2. Versionamento de objetos habilitado no bucket principal

<img src="./assets/02-s3-versioning-active.webp" alt="Painel do Amazon S3 confirmando Bucket Versioning habilitado" width="100%">

### 3. Regras de Lifecycle configuradas para transições Standard-IA e Glacier

<img src="./assets/03-s3-lifecycle-rules.webp" alt="Configuração de S3 Lifecycle Rules para Standard-IA e Glacier" width="100%">

### 4. Server Access Logging direcionando logs para o bucket de auditoria

<img src="./assets/04-s3-server-logging-config.webp" alt="Configuração de Server Access Logging apontando para bucket de auditoria" width="100%">

> [!IMPORTANT]
> Identificadores de conta e nomes reais de buckets foram mascarados por boas práticas de segurança.

---

## 💡 Principais Aprendizados

- **Versionamento exige Lifecycle complementar:** O *Object Versioning* protege contra exclusões acidentais via *Delete Markers*, mas versões antigas continuam sendo cobradas se não houver regras de expiração para *noncurrent versions*.
- **Segregação de logs evita loops de custo:** Gravar *Server Access Logs* no mesmo bucket monitorado gera um ciclo infinito de criação de objetos de log; separar o bucket de destino é requisito obrigatório.
- **Pre-signed URLs reduzem superfície de ataque:** Delegar leitura temporária com assinatura SigV4 e TTL curto evita proliferação de usuários IAM estáticos ou exposição pública de buckets.

---

## 💰 Consciência de Custos & Limpeza

| Recurso | Free Tier? | Custo Estimado |
| --- | --- | --- |
| S3 Standard | ✅ 5 GB / 2.000 PUTs / 20.000 GETs | $0,00 |
| S3 Glacier / Lifecycle | Cobrado apenas após transição (30–90 dias) | $0,00 |
| **Total Estimado** | | **$0,00** |

**Checklist de limpeza (Teardown):**

1. Desabilitar **Server Access Logging** no bucket principal antes de esvaziar o bucket de logs.
2. Esvaziar todas as versões e *Delete Markers* em ambos os buckets (`Empty bucket`).
3. Excluir o bucket de dados e o bucket de logs.

---

## 🔗 Referências

- [Managing Your Storage Lifecycle — Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html)
- [Logging Requests Using Server Access Logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html)
- [Sharing Objects with Presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ShareObjectPreSignedURL.html)
- [Módulo Terraform de Referência: `iac/s3-secure-governance`](../../../iac/s3-secure-governance/)

---

## 🏷️ Competências Demonstradas

`S3` `Versionamento` `Lifecycle Rules` `Pre-signed URLs` `Server Access Logging` `FinOps` `Glacier` `🟢 Fundamental`

---

[← Voltar ao índice](../../../README.md)
