<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 04 — Full-Stack Serverless (S3, API Gateway e Lambda)

![Domain](https://img.shields.io/badge/Domain-Serverless-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Intermedi%C3%A1rio-F59E0B?style=flat-square)
![Type](https://img.shields.io/badge/Type-Full--Stack%20Serverless-232F3E?style=flat-square)

## 🚀 Resumo

Arquitetura Full-Stack Serverless Moderna: Neste laboratório, construí uma aplicação completa de "Jogo de Adivinhação" utilizando apenas serviços gerenciados. Hospedei o front-end estático (HTML/JS) no **Amazon S3**, utilizei o **Amazon API Gateway** para expor uma interface REST e desenvolvi a lógica de processamento no backend com **AWS Lambda (Node.js)**. Esta arquitetura demonstra como criar aplicações escaláveis que custam zero enquanto não estão sendo acessadas, eliminando a necessidade de gerenciar servidores ou máquinas virtuais.

---

## 💼 Caso de Uso Real

- **Indústria:** Marketing Digital e Hotsites Promocionais
- **Problema:** Uma agência precisava lançar um site para uma campanha de apenas uma semana. Eles esperavam picos imensos de acessos logo após os comerciais na TV, mas nos outros horários o site ficaria vazio. Manter servidores ligados 24/7 para aguentar o pico seria extremamente caro e ineficiente.
- **Solução:** Implementei uma solução Full-Stack Serverless. Coloquei o site estático no S3 (Static Website Hosting), que aguenta tráfego massivo com custo baixíssimo. Para a parte interativa da promoção, usei Lambda + API Gateway. O resultado foi um site que escala instantaneamente para milhares de usuários simultâneos durante os comerciais e que não cobra absolutamente nada pelos períodos de inatividade, economizando 90% do orçamento original de infraestrutura.

---

## 🎯 Objetivos de Aprendizado

- Hospedar sites estáticos com alta disponibilidade via **Amazon S3 Static Website Hosting**.
- Desenvolver lógica de backend em **Node.js** rodando em **AWS Lambda**.
- Criar e publicar endpoints RESTful utilizando o **Amazon API Gateway**.
- Configurar e entender o **CORS (Cross-Origin Resource Sharing)** para permitir que o front-end no S3 se comunique com a API.
- Integrar o front-end com o backend utilizando chamadas `fetch()` em JavaScript nativo.
- Validar a comunicação síncrona entre serviços desacoplados na AWS.

---

## 🛠️ Serviços AWS Utilizados

| Serviço | Papel no Lab |
|---------|-------------|
| **Amazon S3** | Hospedagem do front-end estático (HTML e JavaScript). |
| **AWS Lambda** | Processamento da lógica do jogo e geração de respostas. |
| **Amazon API Gateway** | Interface de entrada para as requisições do navegador. |

---

## 🏗️ Arquitetura da Solução

<div align="center">
  <img src="./assets/architecture-lambda-s3-game.drawio.webp" alt="Arquitetura Serverless" width="700">
</div>

---

## 🔒 Segurança & Well-Architected

- **Controles aplicados no lab:**
  - Backend [src/backend/lambda_function.py](./src/backend/lambda_function.py) utiliza `secrets.randbelow()` (CSPRNG), `json.dumps()`, validação estrita de entrada (HTTP 400 fora do intervalo `1–10`) e CORS parametrizado via `ALLOWED_ORIGIN`.
  - Frontend [src/frontend/index.html](./src/frontend/index.html) usa `encodeURIComponent`, `textContent` (anti-XSS) e placeholder `<YOUR_API_GATEWAY_URL>`.
- **Endurecimento para produção (Production Hardening):**
  - Hospedar o frontend em **bucket S3 privado atrás do Amazon CloudFront (OAC)** com HTTPS obrigatório.
  - Configurar **throttling** no API Gateway e **AWS WAF** para mitigar abuso automatizado contra endpoints públicos.

---

## 🖥️ Etapas do Laboratório

### 1. ⚙️ Backend e Lógica (Lambda)

- **Ação:** Criei uma função Lambda em Node.js 20.x.
- **Lógica:** Desenvolvi um handler que recebe um número via JSON, compara com um número secreto e retorna se o palpite foi alto, baixo ou correto, incluindo os headers necessários para o navegador aceitar a resposta.

### 2. 🛡️ Interface de Comunicação (API Gateway)

- **Ação:** Configurei uma API REST com o método POST.
- **CORS:** Ativei o suporte a CORS no API Gateway para permitir que o domínio do S3 (origem diferente) fizesse requisições para a API sem ser bloqueado pela segurança do navegador.

### 3. 🔍 Hospedagem e Conexão (S3)

- **Ação:** Criei um bucket, desativei o bloqueio de acesso público e ativei o "Static Website Hosting".
- **Integração:** No arquivo `index.html`, inseri a URL do endpoint gerado pelo API Gateway. Fiz o upload do arquivo para o bucket e obtive a URL pública do site.

### 4. 🧰 Validação Final

- **Teste:** Acessei o site pelo navegador, digitei os palpites e recebi as respostas instantâneas vindas da Lambda através do API Gateway, confirmando que toda a cadeia de serviços estava comunicando perfeitamente.

---

## 📸 Evidências de Execução

### 1. Código e Configuração da Lambda

<img src="./assets/01-lambda-configuration.webp" alt="Código e Configuração da Lambda" width="100%">

### 2. Rotas e Mock CORS no API Gateway

<img src="./assets/02-api-gateway-routes.webp" alt="Rotas e Mock CORS no API Gateway" width="100%">

### 3. Hospedagem de Website Estático no S3

<img src="./assets/03-s3-website-bucket.webp" alt="Hospedagem de Website Estático no S3" width="100%">

### 4. Interface do Jogo e Validação Final

<img src="./assets/04-game-interface-result.webp" alt="Interface do Jogo e Validação Final" width="100%">

---

## 💡 Principais Aprendizados

- **Desacoplamento Total:** Front-end e Backend podem (e devem) viver em lugares diferentes. Isso permite escalar cada parte de forma independente.
- **O desafio do CORS:** Aprendi que o navegador é rigoroso com chamadas entre domínios diferentes. Configurar os headers `Access-Control-Allow-Origin` corretamente no API Gateway é o que permite essa arquitetura funcionar.
- **Servidores Invisíveis:** A maior vantagem é a paz de espírito. Não há sistema operacional para atualizar, nem servidor para monitorar se vai cair. A AWS gerencia toda a infraestrutura embaixo da aplicação.

---

## 💰 Consciência de Custos & Limpeza

| Recurso | Free Tier? | Custo Estimado |
|---------|-----------|----------------|
| AWS Lambda | ✅ 1 Milhão de chamadas/mês | $0,00 |
| Amazon API Gateway | ✅ 1 Milhão de chamadas/mês | $0,00 |
| Amazon S3 | ✅ Hospedagem gratuita até 5GB | $0,00 |
| **Total Estimado** | | **$0,00** |

**Checklist de limpeza (Teardown):**

1. Excluir a API no **Amazon API Gateway**.
2. Excluir a função **AWS Lambda**, sua Role IAM e o **CloudWatch Log Group**.
3. Esvaziar e excluir o bucket **Amazon S3** do frontend.

---

## 🔗 Referências

- [Hosting a Static Website on Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteHosting.html)
- [Enabling CORS on Amazon API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/how-to-cors.html)
- [Building Lambda Functions with Python](https://docs.aws.amazon.com/lambda/latest/dg/lambda-python.html)
- [Artigo no Blog: Passo a Passo Técnico](https://labs.caiocesar.tec.br/post/full-stack-serverless-com-s3-api-gateway-e-lambda-aplicacao-web-na-aws)

---

## 🏷️ Competências Demonstradas

`AWS Lambda` `Amazon API Gateway` `Amazon S3 Static Hosting` `CORS` `Serverless Full-Stack` `Node.js` `🟡 Intermediário`

---

[← Voltar ao índice](../../../README.md)
