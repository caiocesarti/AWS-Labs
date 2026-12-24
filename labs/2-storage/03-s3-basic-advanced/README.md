<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 03 — Amazon S3: Block Public Access, Recuperação de Versões e Pre-signed URLs (TTL 60s)

![Domain](https://img.shields.io/badge/Domain-Storage-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Fundamental-22C55E?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On-232F3E?style=flat-square)

## 🚀 Resumo

Enquanto o Lab 02 concentra-se em governança de longo prazo (*Lifecycle* e *Server Access Logging*), este laboratório aprofunda o **controle de acesso perimetral e a validação prática de expiração** no Amazon S3: bloqueio total de acesso público (**Block Public Access**), testes de sobrescrita/recuperação com **Object Versioning** e verificação ponta a ponta do ciclo de vida (HTTP `200` → HTTP `403 AccessDenied`) de uma **Pre-signed URL** com validade estrita de 60 segundos.

---

## 💼 Caso de Uso Real

- **Indústria:** Consultoria / Auditoria Fiscal
- **Problema:** Equipes de controladoria precisam enviar recibos fiscais confidenciais para analistas externos sem relaxar ACLs/políticas do bucket e sem anexar arquivos grandes em e-mails (violando políticas de DLP). Além disso, edições recorrentes nos arquivos expõem os dados a sobrescrita acidental.
- **Solução:** Manter o bucket 100% privado com **Block Public Access**, ativar **Object Versioning** para preservação imutável de versões anteriores e gerar uma **Pre-signed URL** com `ExpiresIn: 60`, transferindo o objeto diretamente pelo backbone da AWS e revogando o acesso automaticamente após 60 segundos.

---

## 🎯 Objetivos de Aprendizado

- Provisionar um bucket Amazon S3 sob **Block Public Access (BPA)** integral.
- Testar sobrescritas de objetos (`Versão 1` vs `Versão 2`) e validar recuperação de histórico via **Object Versioning**.
- Configurar regra de transição automática para **S3 Glacier Instant Retrieval** após 30 dias.
- Validar na prática o comportamento HTTP `200` (ativo) e HTTP `403 AccessDenied` (expirado) de uma **Pre-signed URL** com TTL de 60 segundos.

---

## 🛠️ Serviços AWS Utilizados

| Serviço | Papel no Lab |
| --- | --- |
| **Amazon S3** | Repositório privado protegido por Block Public Access, Versioning e regra de transição Glacier Instant Retrieval. |
| **S3 Pre-signed URLs** | Mecanismo de delegação temporária baseado em assinatura SigV4 sem provisionar credenciais IAM externas. |

---

## 🏗️ Arquitetura da Solução

<div align="center">
  <img src="./assets/architecture-s3-basic-advanced.webp" alt="Arquitetura S3 com Block Public Access, Object Versioning e Pre-signed URL com TTL de 60 segundos" width="700">
</div>

---

## 🔒 Segurança & Well-Architected

- **Controles aplicados no lab:**
  - **Block Public Access** impede exposição acidental mesmo que ACLs ou políticas permissivas sejam anexadas posteriormente.
  - **Pre-signed URLs** com TTL mínimo (60 segundos) aplicam o princípio de acesso *Just-in-Time* e menor privilégio.
  - **Object Versioning** protege contra sobrescritas e exclusões acidentais durante manipulação operacional.
- **Endurecimento para produção (Production Hardening):**
  - Gerar Pre-signed URLs a partir de uma **IAM Role (STS)** com escopo mínimo (`s3:GetObject` no prefixo exato) — lembre-se de que a URL expira imediatamente se as credenciais da sessão STS expirarem antes do TTL configurado.
  - Enforçar criptografia **SSE-KMS**, exigir **TLS** (`aws:SecureTransport`) e registrar downloads críticos via **CloudTrail Data Events**.

---

## 🖥️ Etapas do Laboratório

### 1. 🛡️ Criação do Bucket Privado (Block Public Access)

- **Ação:** Criei o bucket privado na região `us-east-1` mantendo todas as 4 travas de **Block Public Access** habilitadas por padrão.

### 2. 🗄️ Testes de Sobrescrita e Versionamento

- **Ação:** Ativei **Object Versioning** e realizei uploads sucessivos do arquivo [src/Lab3.txt](./src/Lab3.txt) (*Versão 1* e *Versão 2*).
- **Validação:** O Amazon S3 preservou ambas as versões com `Version ID` distintos, permitindo restauração imediata sem perda de dados.

### 3. 📉 Regra de Transição para Glacier Instant Retrieval

- **Ação:** Configurei a regra de Lifecycle `MoverParaGlacierApos30Dias` para migrar objetos inativos para *Glacier Instant Retrieval* após 30 dias.

### 4. 🔗 Validação de Expiração da Pre-signed URL (TTL 60s)

- **Ação:** Gerei uma Pre-signed URL com validade de `60` segundos para o objeto privado.
- **Validação:** Em janela anônima, o primeiro acesso retornou **HTTP 200** com o conteúdo do objeto; após 60 segundos, o recarregamento retornou **HTTP 403 (`AccessDenied`)**, comprovando a expiração automática da assinatura criptográfica.

---

## 📸 Evidências de Execução

### 1. Histórico de versões ativo no console do Amazon S3

<img src="./assets/01-s3-versioning-active.webp" alt="Console do Amazon S3 exibindo versões preservadas do objeto Lab3.txt" width="100%">

### 2. Download autorizado via Pre-signed URL dentro da janela de 60 segundos

<img src="./assets/02-s3-presigned-url.webp" alt="Navegador exibindo acesso bem-sucedido ao arquivo via Pre-signed URL ativa" width="100%">

### 3. Bloqueio HTTP 403 AccessDenied após expiração da Pre-signed URL

<img src="./assets/03-s3-presigned-url-expired.webp" alt="Resposta HTTP 403 AccessDenied confirmando expiração da Pre-signed URL" width="100%">

> [!IMPORTANT]
> Identificadores de conta e bucket foram mascarados por boas práticas de segurança. O arquivo de teste utilizado está disponível em [src/Lab3.txt](./src/Lab3.txt).

---

## 💡 Principais Aprendizados

- **Recuperação granular contra sobrescrita:** Com o versionamento ativo, sobrescrever um arquivo com o mesmo nome não destrói a versão anterior; cada alteração recebe um `Version ID` imutável.
- **Expiração determinística sem estado:** Pre-signed URLs não exigem revogação manual nem infraestrutura adicional de autenticação; a assinatura SigV4 torna-se inválida automaticamente no instante em que o TTL expira.
- **Limpeza de buckets versionados:** Para excluir um bucket com versionamento habilitado, é necessário remover todas as versões anteriores e *Delete Markers* antes da exclusão final.

---

## 💰 Consciência de Custos & Limpeza

| Recurso | Free Tier? | Custo Estimado |
| --- | --- | --- |
| S3 Standard | ✅ 5 GB / mês | $0,00 |
| **Total Estimado** | | **$0,00** |

**Checklist de limpeza (Teardown):**

1. Selecionar **Show versions** no bucket e remover todas as versões e *Delete Markers* (`Empty bucket`).
2. Excluir o bucket criado para o laboratório.

---

## 🔗 Referências

- [Blocking Public Access to Your Amazon S3 Storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html)
- [Using Versioning in S3 Buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html)
- [Downloading Objects Using Presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html)

---

## 🏷️ Competências Demonstradas

`S3` `Block Public Access` `Versionamento` `Lifecycle Rules` `Pre-signed URLs` `Glacier Instant Retrieval` `🟢 Fundamental`

---

[← Voltar ao índice](../../../README.md)
