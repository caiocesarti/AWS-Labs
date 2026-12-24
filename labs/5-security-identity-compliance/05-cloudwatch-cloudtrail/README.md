<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 05 — Monitoramento e Auditoria com CloudWatch e CloudTrail

![Domain](https://img.shields.io/badge/Domain-Security%20%26%20Compliance-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Intermedi%C3%A1rio-F59E0B?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On-232F3E?style=flat-square)

## 🚀 Resumo

Telemetria de Infraestrutura e Governança Forense: Neste laboratório, estabeleci um ambiente de observabilidade nativa na AWS. Configurei alarmes estruturais para monitorar a utilização de CPU em instâncias EC2 sob testes de estresse. Paralelamente, habilitei o rastreamento galopante de atividades via **AWS CloudTrail**, garantindo o registro de todas as chamadas de API da conta e exportando-as para um bucket S3 com criptografia.

---

## 💼 Caso de Uso Real

- **Indústria:** Operações de SRE (Site Reliability Engineering)
- **Problema:** Um e-commerce sofria quedas noturnas silenciosas. Os servidores travavam em 100% de CPU, mas a equipe só descobria o problema horas depois através de reclamações de clientes. Além disso, não era possível saber se as alterações na rede foram feitas por um erro de script ou por uma ação manual de algum colaborador.
- **Solução:** Implementei uma estratégia de defesa em duas frentes. Configurei o **Amazon CloudWatch** para monitorar a CPU. Se o uso ultrapassar 70%, ele dispara um alerta por e-mail via **Amazon SNS**, me notificando no celular em tempo real. Para a auditoria, ativei o **AWS CloudTrail**, que grava todos os logs de "quem fez o quê" no S3. Agora, posso identificar a causa raiz da performance e o autor da mudança na infraestrutura em segundos.

---

## 🎯 Objetivos de Aprendizado

- Criar alarmes de telemetria no **CloudWatch** para monitorar métricas de hardware (`CPUUtilization`).
- Orquestrar notificações automáticas por e-mail utilizando tópicos do **Amazon SNS**.
- Habilitar e configurar o **AWS CloudTrail** para auditoria contínua de eventos de gerenciamento.
- Realizar testes de estresse sintéticos em instâncias Linux para validar a ativação dos alarmes.
- Armazenar logs de auditoria de forma segura e duradoura no **Amazon S3**.

---

## 🛠️ Serviços AWS Utilizados

| Serviço | Papel no Lab |
|---------|-------------|
| **Amazon CloudWatch** | Monitoramento de métricas e disparo de alarmes. |
| **AWS CloudTrail** | Auditoria e registro de trilhas de API da conta. |
| **Amazon SNS** | Serviço de mensagens para envio dos alertas de e-mail. |
| **Amazon EC2** | Servidor alvo onde executei os testes de carga. |
| **Amazon S3** | Repositório final para arquivamento dos logs de auditoria. |

---

## 🏗️ Arquitetura da Solução

<div align="center">
  <img src="./assets/architecture-cloudwatch-cloudtrail.drawio.webp" alt="Arquitetura da Solução" width="700">
</div>

---

## 🔒 Segurança & Well-Architected

- **Controles aplicados no lab:**
  - Observabilidade operacional (**CloudWatch Alarms + SNS**) combinada com trilha imutável de auditoria de chamadas de API (**AWS CloudTrail → S3**).
  - Rastreamento completo de eventos de governança (`Who`, `What`, `When`, `SourceIP`) para resposta a incidentes.
- **Endurecimento para produção (Production Hardening):**
  - Habilitar **Organization Trail multi-região**, **Log File Integrity Validation** (SHA-256 digest), criptografia **SSE-KMS** no bucket de logs centralizado (conta dedicada de *Log Archive*) e **S3 Object Lock**.
  - Integrar CloudTrail ao CloudWatch Logs com **Metric Filters** para alertas críticos (ex.: uso da conta root, alteração de IAM/KMS/CloudTrail).

---

## 🖥️ Etapas do Laboratório

### 1. ⚙️ Deploy do Monitoramento EC2

- **Ação:** Provisionei uma instância Linux e criei um alarme no CloudWatch.
- **Configuração:** Defini que, se a CPU ficar acima de 70% por 5 minutos, o estado deve mudar para `In Alarm`. Vinculei um tópico SNS para que eu receba um e-mail imediatamente após o disparo.

### 2. 🛡️ Teste de Estresse (CPU Spike)

- **Ação:** Acessei a instância via SSH e instalei o pacote `stress`.
- **Comando:** Executei o comando `stress --cpu 8 --timeout 600` para forçar o processamento ao máximo.
- **Validação:** Acompanhei o gráfico no CloudWatch subir até os 100% e validei o recebimento do e-mail de alerta em poucos minutos.

### 3. 🔍 Ativação da Trilha de Auditoria (CloudTrail)

- **Ação:** Ativei o CloudTrail em todas as regiões da conta.
- **Configuração:** Criei uma "Trail" focada em eventos de gerenciamento para gravar todas as ações feitas via console ou CLI. Direcionei a saída para um bucket S3 exclusivo, garantindo que os registros sejam imutáveis e persistentes.

---

## 📸 Evidências de Execução

<details>
<summary><b>📸 Expandir todas as 16 evidências de execução</b></summary>

### 1. Criação do alarme no CloudWatch

<img src="./assets/01-create-alarm-cloudwatch.webp" alt="Criação do alarme no CloudWatch" width="100%">

### 2. Seleção de métricas de CPU para o alarme

<img src="./assets/02-select-metric-alarms-cloudwatch.webp" alt="Seleção de métricas de CPU para o alarme" width="100%">

### 3. Gráfico de métricas selecionadas

<img src="./assets/03-select-metric-alarms-graphed-metrics.webp" alt="Gráfico de métricas selecionadas" width="100%">

### 4. Especificação da métrica alvo (CPUUtilization)

<img src="./assets/04-specify-metric.webp" alt="Especificação da métrica alvo (CPUUtilization)" width="100%">

### 5. Definição de condições e threshold (>70%)

<img src="./assets/05-conditions.webp" alt="Definição de condições e threshold acima de 70 por cento" width="100%">

### 6. Configuração das ações de notificação (SNS)

<img src="./assets/06-configure-actions.webp" alt="Configuração das ações de notificação (SNS)" width="100%">

### 7. Detalhes e nome do alarme

<img src="./assets/07-add-alarm-details.webp" alt="Detalhes e nome do alarme" width="100%">

### 8. Preview e criação final do alarme

<img src="./assets/08-preview-and-create.webp" alt="Preview e criação final do alarme" width="100%">

### 9. Criação da trilha de auditoria no CloudTrail

<img src="./assets/09-create-trail-cloudtrail.webp" alt="Criação da trilha de auditoria no CloudTrail" width="100%">

### 10. Seleção de tipos de eventos de log

<img src="./assets/10-choose-log-events.webp" alt="Seleção de tipos de eventos de log" width="100%">

### 11. Revisão e criação da trilha

<img src="./assets/11-review-and-create.webp" alt="Revisão e criação da trilha" width="100%">

### 12. Painel de trilhas ativas no CloudTrail

<img src="./assets/12-trails.webp" alt="Painel de trilhas ativas no CloudTrail" width="100%">

### 13. Confirmação de assinatura do tópico SNS

<img src="./assets/13-subscription-confirm-sns.webp" alt="Confirmação de assinatura do tópico SNS" width="100%">

### 14. Estado "In Alarm" ativado no CloudWatch

<img src="./assets/14-in-alarm.webp" alt="Estado In Alarm ativado no CloudWatch" width="100%">

### 15. Notificação SNS disparada com sucesso

<img src="./assets/15-notification-sns.webp" alt="Notificação SNS disparada com sucesso" width="100%">

### 16. E-mail de alerta recebido confirmando o disparo

<img src="./assets/16-alarm-email-received.webp" alt="E-mail de alerta recebido confirmando o disparo" width="100%">

</details>

---

## 💡 Principais Aprendizados

- **Métricas de Host vs Sistema:** O CloudWatch vê o que a AWS vê (CPU, rede, status). Para monitorar o que acontece *dentro* do Linux (como uso de memória RAM), aprendi que é necessário instalar o `CloudWatch Agent`.
- **Automatização de Resposta:** Alarmes não servem apenas para avisar humanos. Eles podem disparar funções Lambda para, por exemplo, desligar automaticamente uma instância que esteja sendo atacada ou consumindo recursos demais.
- **Auditoria Permanente:** Enquanto o CloudTrail retém 90 dias de histórico por padrão, exportar esses logs para o S3 permite manter um arquivo histórico de anos, essencial para conformidade e investigações forenses.

---

## 💰 Consciência de Custos & Limpeza

| Recurso | Free Tier? | Custo Estimado |
|---------|-----------|----------------|
| AWS CloudWatch | ✅ 10 alarmes incluídos no Free Tier | $0,00 |
| AWS CloudTrail | ✅ A primeira trilha (Trail) é gratuita | $0,00 |

**Checklist de limpeza (Teardown):**

1. Encerrar a instância **EC2** usada no teste de carga.
2. Excluir o **CloudWatch Alarm**, o tópico **SNS** e a trilha adicional do **CloudTrail** (se criada além da trilha gratuita).
3. Esvaziar e excluir o bucket **S3** de logs de teste.

---

## 🔗 Referências

- [Amazon CloudWatch User Guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html)
- [AWS CloudTrail User Guide](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html)
- [Validating CloudTrail Log File Integrity](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-intro.html)
- [Artigo no Blog: Passo a Passo Técnico](https://labs.caiocesar.tec.br/post/monitoramento-e-auditoria-com-cloudwatch-e-cloudtrail-or-laboratorio-aws)

---

## 🏷️ Competências Demonstradas

`AWS CloudWatch` `AWS CloudTrail` `Amazon SNS` `Métricas de CPU` `Auditoria de Logs` `Stress Testing` `Governança Cloud` `🟡 Intermediário`

---

[← Voltar ao índice](../../../README.md)
