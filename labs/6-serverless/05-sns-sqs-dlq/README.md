<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 05 — Tópico SNS, Filas SQS e Dead-Letter Queue (DLQ)

![Domain](https://img.shields.io/badge/Domain-Serverless-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Intermedi%C3%A1rio-F59E0B?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%2B%20Policy-232F3E?style=flat-square)

## 🚀 Resumo

Mensageria Assíncrona e Resiliência Distribuída: Neste laboratório, implementei uma arquitetura de mensageria altamente resiliente utilizando **Amazon SNS** e **Amazon SQS**. Configurei um modelo Pub/Sub para desacoplar a comunicação entre serviços e implementei uma **Dead-Letter Queue (DLQ)** para gerenciar falhas. Garanti a tolerância a erros através de uma **Redrive Policy**, permitindo que mensagens que falham no processamento sejam isoladas para análise sem interromper o fluxo principal do sistema.

---

## 💼 Caso de Uso Real

- **Indústria:** Processamento Financeiro e Microserviços
- **Problema:** Um sistema monolítico de cobrança tentava processar milhares de boletos em lote. Se um único boleto estivesse com dados corrompidos, o script de PDF travava e toda a fila de processamento parava, atrasando a entrega de todos os outros boletos válidos e gerando prejuízo operacional.
- **Solução:** Desacoplei o sistema utilizando SQS e SNS. Agora, cada pedido de boleto é uma mensagem individual. Se um boleto falha (por exemplo, 3 vezes seguidas), a Fila Principal o remove e o envia automaticamente para uma **Fila de Mensagens Mortas (DLQ)**. Isso permite que o sistema continue processando os próximos boletos normalmente, enquanto eu posso analisar calmamente apenas as mensagens que falharam na DLQ para corrigir o erro de dados específico.

---

## 🎯 Objetivos de Aprendizado

- Criar e configurar **Tópicos SNS** para distribuição de mensagens (Fan-out).
- Provisionar **Filas SQS** padrão para armazenamento assíncrono de tarefas.
- Implementar **Dead-Letter Queues (DLQ)** para isolamento de mensagens problemáticas (Poison Messages).
- Configurar **Redrive Policies** com o parâmetro `maxReceiveCount` para controle de tentativas de reprocessamento.
- Aplicar **Resource-Based Policies** no SQS para permitir que o SNS envie mensagens para a fila com segurança.
- Simular falhas de processamento e validar a migração automática de mensagens para a DLQ.

---

## 🛠️ Serviços AWS Utilizados

| Serviço | Papel no Lab |
|---------|-------------|
| **Amazon SNS** | Barramento de notificações que distribui mensagens para os assinantes. |
| **Amazon SQS** | Filas de processamento (Principal) e de contingência (DLQ). |
| **AWS IAM** | Políticas de acesso para permitir a integração segura entre SNS e SQS. |

---

## 🏗️ Arquitetura da Solução

<div align="center">
  <img src="./assets/architecture-sns-sqs-dlq.drawio.webp" alt="Arquitetura SNS + SQS DLQ" width="700">
</div>

---

## 🔒 Segurança & Well-Architected

- **Controles aplicados no lab:**
  - **Dead-Letter Queue (DLQ)** com `maxReceiveCount` isola *poison-pill messages* impedindo loops infinitos de falha e degradação dos consumidores.
  - Resource Policy [src/sqs-queue-policy.json](./src/sqs-queue-policy.json) restringe `sqs:SendMessage` do SNS com condições **`aws:SourceArn` + `aws:SourceAccount`** (mitigação de *Confused Deputy*).
- **Endurecimento para produção (Production Hardening):**
  - Habilitar **SSE-KMS** no tópico SNS e nas filas SQS (principal e DLQ) e exigir `aws:SecureTransport`.
  - Criar **CloudWatch Alarm** em `ApproximateNumberOfMessagesVisible > 0` na DLQ e usar **SQS DLQ Redrive** após correção do bug.

---

## 🖥️ Etapas do Laboratório

### 1. ⚙️ Estrutura de Filas (SQS)

- **Ação:** Criei duas filas: `Orders_Queue` e `Orders_DLQ`.
- **Configuração:** Na fila principal (`Orders_Queue`), ativei a Dead-Letter Queue selecionando a `Orders_DLQ` e defini o `Maximum receives` como 3.

### 2. 🛡️ Canal de Distribuição (SNS)

- **Ação:** Criei um tópico SNS chamado `Order_Events`.
- **Assinatura:** Adicionei a `Orders_Queue` como assinante deste tópico.
- **Permissão:** Atualizei a Access Policy da fila SQS para permitir que o ARN do meu tópico SNS execute a ação `sqs:SendMessage`.

### 3. 🔍 Simulação de "Mensagem Venenosa"

- **Ação:** Enviei uma mensagem de teste pelo console do SNS.
- **Falha Controlada:** No console do SQS, visualizei a mensagem, mas não a apaguei (simulando um erro no worker que não consegue completar o processamento). Repeti o processo de "leitura" 3 vezes.

### 4. 🧰 Verificação da DLQ

- **Resultado:** Após a terceira tentativa frustrada, a mensagem desapareceu da fila principal e apareceu instantaneamente na `Orders_DLQ`, provando que o mecanismo de Redrive funcionou e a mensagem foi isolada com sucesso.

---

## 📸 Evidências de Execução

<details>
<summary><b>📸 Expandir todas as 11 evidências de execução</b></summary>

### 1. Criação das Filas SQS

<img src="./assets/01-create-queues.webp" alt="Criação das Filas SQS" width="100%">

### 2. Configuração da DLQ

<img src="./assets/02-create-queue-dlq.webp" alt="Configuração da DLQ" width="100%">

### 3. Configuração da Fila Principal e Redrive Policy

<img src="./assets/03-create-queue-principal.webp" alt="Configuração da Fila Principal e Redrive Policy" width="100%">

### 4. Criação do Tópico SNS

<img src="./assets/04-create-topic.webp" alt="Criação do Tópico SNS" width="100%">

### 5. Inscrição (Subscription) da Fila no Tópico

<img src="./assets/05-create-subscription.webp" alt="Inscrição (Subscription) da Fila no Tópico" width="100%">

### 6. Edição da Access Policy da Fila

<img src="./assets/06-edit-queue-policy.webp" alt="Edição da Access Policy da Fila" width="100%">

### 7. Teste de Publicação de Mensagem no SNS

<img src="./assets/07-publish-message.webp" alt="Teste de Publicação de Mensagem no SNS" width="100%">

### 8. Mensagem Enviada e Disponível na Fila

<img src="./assets/08-send-and-receive-messages.webp" alt="Mensagem Enviada e Disponível na Fila" width="100%">

### 9. Mensagem Isolada na DLQ Após Falhas

<img src="./assets/09-overview-sqs-dlq.webp" alt="Mensagem Isolada na DLQ Após Falhas" width="100%">

### 10. Visão Geral da Fila Principal

<img src="./assets/10-overview-sqs-principal.webp" alt="Visão Geral da Fila Principal" width="100%">

### 11. Visão Geral do Tópico SNS

<img src="./assets/11-overview-sns-topic.webp" alt="Visão Geral do Tópico SNS" width="100%">

</details>

---

## 💡 Principais Aprendizados

- **Resiliência Sistemática:** O uso de DLQ evita o travamento de workers. Se uma mensagem é "perversa" e quebra o código, ela não deve ficar bloqueando outras mensagens saudáveis para sempre.
- **O Princípio do Desacoplamento:** O SNS não precisa saber se a fila está cheia ou offline. Ele entrega a mensagem e o SQS garante a retenção até que o processamento seja possível.
- **Políticas de Acesso (IAM):** Entendi que para o SNS falar com o SQS, não basta apenas "assinar", é preciso que a Fila dê autorização explícita para o Tópico escrever nela.

---

## 💰 Consciência de Custos & Limpeza

| Recurso | Free Tier? | Custo Estimado |
|---------|-----------|----------------|
| Amazon SNS | ✅ 1 Milhão de publicações gratuitas/mês | $0.00 |
| Amazon SQS | ✅ 1 Milhão de requisições gratuitas/mês | $0.00 |
| **Total Estimado** | | **$0.00** |

**Checklist de limpeza (Teardown):**

1. Excluir a assinatura (Subscription) e o tópico **Amazon SNS**.
2. Excluir a fila principal e a **Dead-Letter Queue (DLQ)** no **Amazon SQS**.

---

## 🔗 Referências

- [Using Amazon SQS Dead-Letter Queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html)
- [Subscribing an Amazon SQS Queue to an Amazon SNS Topic](https://docs.aws.amazon.com/sns/latest/dg/sns-sqs-as-subscriber.html)
- [Security Best Practices for Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-security-best-practices.html)
- [Artigo no Blog: Passo a Passo Técnico](https://labs.caiocesar.tec.br/post/sns-sqs-e-dead-letter-queue-mensageria-assincrona-e-resiliencia-na-aws)

---

## 🏷️ Competências Demonstradas

`Amazon SNS` `Amazon SQS` `Dead-Letter Queue (DLQ)` `Assíncronismo` `Microserviços` `Resiliência de Dados` `🟡 Intermediário`

---

[← Voltar ao índice](../../../README.md)
