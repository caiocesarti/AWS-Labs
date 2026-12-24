<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 02 — API Gateway Stages & Lambda Aliases

![Domain](https://img.shields.io/badge/Domain-Serverless-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Intermedi%C3%A1rio-F59E0B?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%2B%20Code-232F3E?style=flat-square)

## 🚀 Resumo

DevOps Serverless e Deploy Blue/Green: Neste laboratório, implementei estratégias seguras de atualização de código utilizando **AWS Lambda** e **Amazon API Gateway**. Configurei o uso de **Versions** imutáveis e **Aliases** (PROD/DEV) para controlar o ciclo de vida da aplicação. Além disso, utilizei **Stage Variables** no API Gateway para rotear o tráfego dinamicamente, permitindo que uma única API aponte para diferentes versões da função Lambda dependendo da URL acessada, garantindo deploys sem downtime e testes seguros em ambiente de desenvolvimento.

---

## 💼 Caso de Uso Real

- **Indústria:** Engenharia de Software e Microserviços
- **Problema:** Em um projeto de sistema bancário, os desenvolvedores atualizavam a mesma função Lambda que os clientes usavam em produção. Uma alteração mal testada derrubou o serviço de pagamentos por horas, pois não havia uma separação entre o código que estava sendo escrito e o código estável que os clientes acessavam.
- **Solução:** Reestruturei o fluxo de deploy. Agora, a Lambda possui uma versão congelada ("versão 1") associada ao **Alias PROD**. O API Gateway possui dois "Stages": `/producao` e `/desenvolvimento`. Configurei uma Stage Variable chamada `lambdaAlias`. Quando o cliente acessa `/producao`, a API usa a variável para chamar o Alias `PROD` (estável). Quando o desenvolvedor acessa `/desenvolvimento`, a API chama o Alias `DEV` (que aponta para o código mais recente, `$LATEST`). Isso isola completamente os erros de desenvolvimento do ambiente crítico de produção.

---

## 🎯 Objetivos de Aprendizado

- Desenvolver funções **AWS Lambda** com lógica de resposta para integração com API Gateway.
- Criar e gerenciar **Versions** imutáveis de funções Lambda.
- Implementar **Aliases** (como `PROD` e `DEV`) para apontar para versões específicas.
- Configurar o **Amazon API Gateway** para expor endpoints REST.
- Utilizar **Stage Variables** no API Gateway (`${stageVariables.lambdaAlias}`) para roteamento dinâmico.
- Validar o conceito de Blue/Green Deployment testando links paralelos de produção e desenvolvimento.

---

## 🛠️ Serviços AWS Utilizados

| Serviço | Papel no Lab |
|---------|-------------|
| **AWS Lambda** | Processamento backend com suporte a versionamento e aliases. |
| **Amazon API Gateway** | Exposição de endpoints e gerenciamento de estágios (Stages). |
| **AWS IAM** | Permissão para que o API Gateway invoque a função Lambda (Resource-based policy). |

---

## 🏗️ Arquitetura da Solução

<div align="center">
  <img src="./assets/architecture-lambda-api-gateway.drawio.webp" alt="Arquitetura de Deploy" width="700">
</div>

---

## 🔒 Segurança & Well-Architected

- **Controles aplicados no lab:**
  - Isolamento estrito de ambientes usando **Lambda Versions imutáveis** + **Aliases** (`dev` vs `prod`) combinados com **API Gateway Stage Variables**, impedindo que alterações em `$LATEST` afetem produção.
  - CORS parametrizado via `ALLOWED_ORIGIN` nos scripts [src/lambda_function_dev.py](./src/lambda_function_dev.py) e [src/lambda_function_prod.py](./src/lambda_function_prod.py).
- **Endurecimento para produção (Production Hardening):**
  - Separar ambientes `dev`, `staging` e `prod` em **Contas AWS distintas** (AWS Organizations) para isolamento completo de blast radius e quotas.
  - Utilizar **Weighted Aliases (Canary / Linear)** integrados ao **AWS CodeDeploy** com rollback automático via alarmes CloudWatch.

---

## 🖥️ Etapas do Laboratório

### 1. ⚙️ Preparação do Backend (Lambda)

- **Ação:** Criei uma função Lambda básica em Python.
- **Versionamento:** Publiquei a "Versão 1" (imutável) e criei os Aliases `PROD` (apontando para a V1) e `DEV` (apontando para o rascunho `$LATEST`).

### 2. 🛡️ Configuração da API Dinâmica

- **Ação:** No API Gateway, criei um recurso `/hello` e um método GET.
- **Roteamento:** Em vez de selecionar a função Lambda fixa pelo nome, utilizei a sintaxe de variável: `MinhaFuncao:${stageVariables.lambdaAlias}`. Isso faz com que a API decida qual versão chamar no momento da requisição.

### 3. 🔍 Criação dos Estágios (Stages)

- **Ação:** Criei dois Stages: `producao` e `desenvolvimento`.
- **Variáveis:** No stage `producao`, defini a variável `lambdaAlias` com o valor `PROD`. No stage `desenvolvimento`, defini o valor `DEV`.

### 4. 🧰 Teste de Validação

- **Resultado DEV:** Ao acessar o link de desenvolvimento, vi as mensagens de rascunho que eu estava editando em tempo real.
- **Resultado PROD:** Ao acessar o link de produção, o sistema retornou apenas a mensagem congelada da Versão 1, provando que as minhas edições recentes não afetaram o ambiente estável.

---

## 📸 Evidências de Execução

<details>
<summary><b>📸 Expandir todas as 20 evidências de execução</b></summary>

### 1. Criação da Função Lambda

<img src="./assets/01-create-lambda-function.webp" alt="Criação da Função Lambda" width="100%">

### 2. Função Criada

<img src="./assets/02-lambda-function-created.webp" alt="Função Criada" width="100%">

### 3. Configuração de Evento de Teste

<img src="./assets/03-configure-test-event.webp" alt="Configuração de Evento de Teste" width="100%">

### 4. Resultado do Teste na Lambda

<img src="./assets/04-test-execution-result.webp" alt="Resultado do Teste na Lambda" width="100%">

### 5. Criação do Alias DEV

<img src="./assets/05-create-alias-dev.webp" alt="Criação do Alias DEV" width="100%">

### 6. Visão Geral da Função Lambda

<img src="./assets/06-lambda-function-overview.webp" alt="Visão Geral da Função Lambda" width="100%">

### 7. Versões Publicadas (Imutabilidade)

<img src="./assets/07-published-versions.webp" alt="Versões Publicadas (Imutabilidade)" width="100%">

### 8. Criação do Alias PROD

<img src="./assets/08-create-alias-prod.webp" alt="Criação do Alias PROD" width="100%">

### 9. Lista de Aliases (PROD e DEV)

<img src="./assets/09-aliases-dev-prod.webp" alt="Lista de Aliases (PROD e DEV)" width="100%">

### 10. Criação do API Gateway

<img src="./assets/10-create-api-gateway.webp" alt="Criação do API Gateway" width="100%">

### 11. Seleção do Tipo de API (REST)

<img src="./assets/11-select-rest-api.webp" alt="Seleção do Tipo de API (REST)" width="100%">

### 12. Criação do Recurso /hello

<img src="./assets/12-create-resource-hello.webp" alt="Criação do Recurso /hello" width="100%">

### 13. Configuração do Método GET Integrado com Lambda (Stage Variable)

<img src="./assets/13-create-method-get-proxy.webp" alt="Configuração do Método GET Integrado com Lambda (Stage Variable)" width="100%">

### 14. Deploy no Stage de Desenvolvimento

<img src="./assets/14-deploy-stage-desenvolvimento.webp" alt="Deploy no Stage de Desenvolvimento" width="100%">

### 15. Edição de Integração (Adicionando Permissões)

<img src="./assets/15-edit-integration-prod.webp" alt="Edição de Integração (Adicionando Permissões)" width="100%">

### 16. Deploy no Stage de Produção

<img src="./assets/16-deploy-stage-producao.webp" alt="Deploy no Stage de Produção" width="100%">

### 17. Visão Geral dos Estágios (Stages)

<img src="./assets/17-stages-overview.webp" alt="Visão Geral dos Estágios (Stages)" width="100%">

### 18. Rotas Expandidas nos Estágios

<img src="./assets/18-stages-expanded-routes.webp" alt="Rotas Expandidas nos Estágios" width="100%">

### 19. Teste de Roteamento Dinâmico: Endpoint Desenvolvimento

<img src="./assets/19-test-result-desenvolvimento.webp" alt="Teste de Roteamento Dinâmico: Endpoint Desenvolvimento" width="100%">

### 20. Teste de Roteamento Dinâmico: Endpoint Produção

<img src="./assets/20-test-result-producao.webp" alt="Teste de Roteamento Dinâmico: Endpoint Produção" width="100%">

</details>

---

## 💡 Principais Aprendizados

- **Versioning = Segurança:** Uma versão publicada nunca muda. Isso dá a segurança de que, se algo quebrar no código novo, eu posso sempre reverter o Alias PROD para uma versão anterior conhecida em segundos.
- **Poder das Stage Variables:** Elas evitam que eu precise duplicar toda a minha API para ter ambientes de teste. O roteamento é feito de forma limpa e programática.
- **Blue/Green Deployment:** Este lab é a base do deploy seguro. Eu posso subir a Versão 2, testá-la no stage de dev e, quando estiver pronto, apenas trocar o Alias PROD da versão 1 para a 2.

---

## 💰 Consciência de Custos & Limpeza

| Recurso | Free Tier? | Custo Estimado |
|---------|-----------|----------------|
| AWS Lambda | ✅ 1 Milhão req/mês gratuitos | $0,00 |
| Amazon API Gateway | ✅ 1 Milhão chamadas/mês (12 meses) | $0,00 |
| **Total Estimado** | | **$0,00** |

**Checklist de limpeza (Teardown):**

1. Excluir a REST API no **Amazon API Gateway** (remove stages `dev` e `prod`).
2. Excluir a função **AWS Lambda** (e suas versões/aliases), a Role IAM e o **CloudWatch Log Group**.

---

## 🔗 Referências

- [AWS Lambda Function Versions & Aliases](https://docs.aws.amazon.com/lambda/latest/dg/configuration-aliases.html)
- [Using API Gateway Stage Variables](https://docs.aws.amazon.com/apigateway/latest/developerguide/stage-variables.html)
- [Implementing Canary Deployments on AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/configuration-aliases.html#configuring-alias-routing)
- [Artigo no Blog: Passo a Passo Técnico](https://labs.caiocesar.tec.br/post/api-gateway-stages-e-lambda-aliases-separando-ambientes-com-aws-serverless)

---

## 🏷️ Competências Demonstradas

`AWS Lambda Aliases` `API Gateway Stages` `Stage Variables` `CI/CD Concepts` `Blue-Green Deployment` `Serverless` `🟡 Intermediário`

---

[← Voltar ao índice](../../../README.md)
