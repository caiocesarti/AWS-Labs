<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 03 — Automação FinOps com Lambda e EventBridge (EC2 Auto-Shutdown)

![Domain](https://img.shields.io/badge/Domain-Serverless-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Avan%C3%A7ado-EF4444?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%2B%20IaC-232F3E?style=flat-square)

## 🚀 Resumo

Automação serverless de **FinOps e Governança de Custos**: implementação de uma função **AWS Lambda (Python/Boto3)** agendada via **Amazon EventBridge** para identificar e desligar automaticamente instâncias **Amazon EC2** ociosas fora do horário comercial, utilizando **filtro obrigatório por tag (`AutoShutdown=true`)**, modo seguro `DRY_RUN` e política IAM com `Condition` por `aws:ResourceTag`.

---

## 💼 Caso de Uso Real

- **Indústria:** Cloud Governance / FinOps Corporativo
- **Problema:** Em ambientes de desenvolvimento e QA, equipes sobem dezenas de instâncias EC2 para testes rápidos e frequentemente esquecem recursos ligados à noite ou nos finais de semana, gerando desperdício mensal expressivo.
- **Solução:** Implementar uma automação agendada no **Amazon EventBridge** invocando uma **AWS Lambda** com escopo estrito por tag (`AutoShutdown=true`). Por padrão, o script executa `StopInstances` (não destrutivo) com suporte opcional a `terminate` e trava `DRY_RUN`, eliminando custos ociosos sem risco de derrubar instâncias críticas de produção.

---

## 🎯 Objetivos de Aprendizado

- Aplicar **Least Privilege** com ABAC (Attribute-Based Access Control) restringindo ações EC2 pela condição `aws:ResourceTag/AutoShutdown`.
- Desenvolver automação multi-região resiliente em **Python (Boto3)** usando paginadores, variáveis de ambiente (`DRY_RUN`, `ACTION`, `TAG_KEY`) e logging estruturado.
- Configurar agendamentos Cron no **Amazon EventBridge** para disparo serverless sem servidores dedicados.
- Validar a execução observando a transição automática de estado da instância EC2 e os logs no CloudWatch.

---

## 🛠️ Serviços AWS Utilizados

| Serviço | Papel no Lab |
| --- | --- |
| **AWS Lambda** | Executa a lógica Python/Boto3 de descoberta e parada/encerramento de EC2 etiquetadas. |
| **Amazon EventBridge** | Agendador serverless (Cron/Rate) que aciona a Lambda periodicamente. |
| **AWS IAM** | Role de execução com permissões mínimas condicionadas a `aws:ResourceTag/AutoShutdown`. |
| **Amazon EC2** | Instâncias-alvo etiquetadas para governança automatizada de custos. |

---

## 🏗️ Arquitetura da Solução

<div align="center">
  <img src="./assets/architecture-lambda-eventbridge.drawio.webp" alt="Arquitetura FinOps com Amazon EventBridge, AWS Lambda, IAM e Amazon EC2" width="700">
</div>

---

## 🔒 Segurança & Well-Architected

- **Controles aplicados no lab:**
  - **ABAC no IAM ([src/iam-policy.json](./src/iam-policy.json)):** `ec2:StopInstances` / `ec2:TerminateInstances` são permitidos **exclusivamente** em instâncias que possuam `aws:ResourceTag/AutoShutdown = true`; logs do CloudWatch são restritos ao log group da função.
  - **Guardrails no código ([src/lambda_function.py](./src/lambda_function.py)):** Padrões seguros (`ACTION=stop` não destrutivo e `DRY_RUN=true`) evitam destruição acidental de workloads caso a função seja testada sem configuração prévia.
  - **Infraestrutura como Código:** Módulo Terraform de referência com SQS DLQ, criptografia KMS, X-Ray e `reserved_concurrent_executions` disponível em [iac/lambda-eventbridge-finops](../../../iac/lambda-eventbridge-finops/).
- **Endurecimento para produção (Production Hardening):**
  - Proteger a tag `AutoShutdown` via **SCP (Service Control Policy)** em contas de produção para impedir desligamentos acidentais.
  - Configurar **SQS Dead-Letter Queue (DLQ)** + alarme CloudWatch em `Errors` para garantir visibilidade caso alguma região falhe.

---

## 🖥️ Etapas do Laboratório

### 1. ⚙️ Criação da Policy e Role IAM (ABAC)

- **Ação:** Criei a policy personalizada baseada em [src/iam-policy.json](./src/iam-policy.json) com permissão de leitura (`ec2:DescribeInstances`, `ec2:DescribeRegions`) e controle condicionado pela tag `AutoShutdown=true`.

### 2. 🛡️ Desenvolvimento e Configuração da Função Lambda

- **Ação:** Implementei [src/lambda_function.py](./src/lambda_function.py) em Python 3.12/3.13 com paginador `describe_instances`, filtro por tag, variáveis de ambiente (`TARGET_REGIONS`, `TAG_KEY`, `TAG_VALUE`, `ACTION`, `DRY_RUN`) e ajuste de `Timeout` (60s) para varredura multi-região.

### 3. 🔍 Agendamento no Amazon EventBridge

- **Ação:** Criei a regra agendada (*Schedule*) no **EventBridge** (expressão `cron` noturna ou `rate(1 minute)` durante a validação em laboratório) apontando para a função Lambda.

### 4. 🧰 Validação Prática

- **Teste:** Provisionei uma instância EC2 etiquetada com `AutoShutdown=true`, validei o modo `DRY_RUN=true` nos logs do CloudWatch e, em seguida, alterei `DRY_RUN=false` confirmando a transição automática de estado da instância.

---

## 📸 Evidências de Execução

<details>
<summary><b>📸 Expandir todas as 18 evidências de execução</b></summary>

### 1. Lista de políticas IAM

<img src="./assets/01-iam-policies-list.webp" alt="Console AWS IAM listando políticas customizadas" width="100%">

### 2. Editor JSON da política de menor privilégio

<img src="./assets/02-policy-json-editor.webp" alt="Editor JSON do IAM com a política de permissões para EC2 e CloudWatch" width="100%">

### 3. Política IAM criada com sucesso

<img src="./assets/03-policy-created-success.webp" alt="Confirmação de criação da política IAM customizada" width="100%">

### 4. Detalhes e escopo da política IAM

<img src="./assets/04-policy-details.webp" alt="Detalhes das permissões atribuídas na política IAM" width="100%">

### 5. Lista de roles do IAM

<img src="./assets/05-iam-roles-list.webp" alt="Lista de roles no console do AWS IAM" width="100%">

### 6. Definição da entidade confiável (`lambda.amazonaws.com`)

<img src="./assets/06-create-role-trusted-entity.webp" alt="Configuração da entidade confiável AWS Lambda na criação da Role" width="100%">

### 7. Associação da política customizada à Role

<img src="./assets/07-create-role-add-permissions.webp" alt="Vinculação da política customizada na Role de execução da Lambda" width="100%">

### 8. Revisão final da Role IAM

<img src="./assets/08-create-role-review.webp" alt="Tela de revisão antes da criação da Role IAM" width="100%">

### 9. Detalhes da Role criada

<img src="./assets/09-role-created-details.webp" alt="Detalhes da Role IAM criada para execução da função Lambda" width="100%">

### 10. Criação da função AWS Lambda

<img src="./assets/10-lambda-create-function.webp" alt="Tela de criação da função Lambda em Python" width="100%">

### 11. Configurações iniciais da função Lambda

<img src="./assets/11-lambda-function-config.webp" alt="Configuração de runtime e Role de execução da função Lambda" width="100%">

### 12. Função Lambda provisionada

<img src="./assets/12-lambda-function-created.webp" alt="Visão geral da função Lambda recém-criada" width="100%">

### 13. Ajuste do Timeout para varredura multi-região

<img src="./assets/13-lambda-edit-timeout.webp" alt="Edição do timeout da função Lambda para suportar múltiplas regiões" width="100%">

### 14. Configuração do Handler da função

<img src="./assets/14-lambda-edit-handler.webp" alt="Configuração do ponto de entrada Handler da função Lambda" width="100%">

### 15. Adição do gatilho Amazon EventBridge

<img src="./assets/15-eventbridge-add-trigger.webp" alt="Seleção do Amazon EventBridge como trigger da função Lambda" width="100%">

### 16. Configuração da expressão de agendamento (Schedule)

<img src="./assets/16-eventbridge-rule-config.webp" alt="Definição da regra de agendamento Cron/Rate no EventBridge" width="100%">

### 17. Visão geral da Lambda com gatilho ativo

<img src="./assets/17-lambda-overview-trigger-active.webp" alt="Diagrama da função Lambda exibindo gatilho EventBridge conectado" width="100%">

### 18. Detalhes finais do gatilho EventBridge

<img src="./assets/18-lambda-trigger-details.webp" alt="Detalhes da regra EventBridge ativa vinculada à função Lambda" width="100%">

</details>

> [!IMPORTANT]
> Identificadores de conta foram mascarados nas capturas por boas práticas de segurança.

---

## 💡 Principais Aprendizados

- **ABAC reduz drasticamente o raio de explosão:** Condicionar permissões destrutivas em `aws:ResourceTag` impede que um bug no script derrube instâncias fora do escopo de FinOps.
- **Guardrails de produção no código:** Padrões `DRY_RUN=true` e `ACTION=stop` garantem validação segura antes de qualquer alteração de estado real.
- **Automação sem infraestrutura fixa:** EventBridge + Lambda substitui servidores Bastion/Jenkins com `crontab`, operando no Free Tier com alta disponibilidade nativa.

---

## 💰 Consciência de Custos & Limpeza

| Recurso | Free Tier? | Custo Estimado |
| --- | --- | --- |
| AWS Lambda | ✅ 1M invocações/mês (sempre grátis) | $0,00 |
| Amazon EventBridge | ✅ Agendamentos dentro do Free Tier | $0,00 |
| **Total Estimado** | | **$0,00** |

**Checklist de limpeza (Teardown):**

1. Desabilitar ou excluir a regra agendada no **Amazon EventBridge**.
2. Excluir a função **AWS Lambda**, seu **CloudWatch Log Group** e a Role/Policy IAM customizadas.
3. Encerrar qualquer instância **EC2** de teste restante.

---

## 🔗 Referências

- [Using AWS Lambda with Amazon EventBridge](https://docs.aws.amazon.com/lambda/latest/dg/services-cloudwatchevents.html)
- [Controlling Access to EC2 Resources Using Tags (ABAC)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/control-access-with-tags.html)
- [Módulo Terraform de Referência: `iac/lambda-eventbridge-finops`](../../../iac/lambda-eventbridge-finops/)
- [Artigo no Blog: Automação com Lambda e EventBridge](https://labs.caiocesar.tec.br/post/automacao-com-lambda-e-eventbridge-terminador-de-ec2-na-aws)

---

## 🏷️ Competências Demonstradas

`AWS Lambda` `Amazon EventBridge` `Cron Jobs` `FinOps` `Boto3` `IAM ABAC` `EC2 Automation` `🔴 Avançado`

---

[← Voltar ao índice](../../../README.md)
