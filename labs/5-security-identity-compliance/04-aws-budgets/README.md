<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 04 — Criando um Orçamento na AWS com Budgets

![Domain](https://img.shields.io/badge/Domain-Security%20%26%20Compliance-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Fundamental-22C55E?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%28FinOps%29-232F3E?style=flat-square)

## 🚀 Resumo

Governança de Custos e FinOps: Neste laboratório, configurei um orçamento mensal proativo na minha infraestrutura AWS utilizando o **AWS Budgets**. Defini limites personalizados para monitorar o faturamento e emitir alertas automáticos por e-mail, protegendo o ambiente contra gastos inesperados causados por esquecimentos ou erros de configuração.

---

## 💼 Caso de Uso Real

- **Indústria:** FinOps (Operações Financeiras na Nuvem)
- **Problema:** Desenvolvedores de uma startup provisionaram instâncias RDS e EC2 potentes para um teste de carga no final de semana e esqueceram de desligá-las. No final do mês, a empresa recebeu uma conta de US$ 2.400,00 por hardware que ficou ligado ociosamente.
- **Solução:** Implementei uma regra de faturamento usando o AWS Budgets. Fixei um teto de gastos para o ambiente de testes. Se o sistema detectar que o custo real ultrapassou 10% do limite, ou se a previsão (Forecast) indicar que o orçamento será estourado até o fim do mês, ele dispara e-mails de alerta para mim. Isso permite que eu interrompa os recursos no momento em que o gasto foge do controle, economizando milhares de dólares em desperdício.

---

## 🎯 Objetivos de Aprendizado

- Compreender o modelo de pagamento por uso da AWS e a necessidade de monitoramento.
- Navegar pelo painel de **Billing and Cost Management** e configurar orçamentos.
- Criar **Cost Budgets** (orçamentos de custo) com valores absolutos.
- Diferenciar entre alertas de custos "Reais" (Actual) e "Previstos" (Forecasted).
- Configurar notificações automáticas por e-mail integradas ao sistema de billing.

---

## 🛠️ Serviços AWS Utilizados

| Serviço | Papel no Lab |
|---------|-------------|
| **AWS Budgets** | Ferramenta principal para criação e monitoramento do teto de gastos. |
| **Amazon SNS** | (Back-end) Responsável por processar e enviar os alertas de e-mail. |

---

## 🏗️ Arquitetura da Solução

<div align="center">
  <img src="./assets/architecture-aws-budgets.drawio.webp" alt="Arquitetura da Solução" width="700">
</div>

---

## 🔒 Segurança & Well-Architected

- **Controles aplicados no lab:**
  - Monitoramento proativo de gastos reais (*Actual*) e previstos (*Forecasted*) atuando também como detector precoce de comprometimento de conta (ex.: cryptojacking).
- **Endurecimento para produção (Production Hardening):**
  - Complementar AWS Budgets com **AWS Cost Anomaly Detection** (detecção baseada em ML) e **AWS Budgets Actions** capazes de aplicar políticas restritivas ou notificar canais Slack/PagerDuty via SNS + AWS Chatbot.
  - Enforçar estratégia de **Cost Allocation Tags** obrigatórias via Tag Policies no AWS Organizations.

---

## 🖥️ Etapas do Laboratório

### 1. ⚙️ Configuração do Orçamento

- **Ação:** Acessei o dashboard de Budgets e criei um novo "Cost Budget".
- **Implementação:** Defini um período mensal recorrente e estipulei um teto de segurança de **US$ 10,00** para proteger minha conta contra surpresas no cartão de crédito.

### 2. 🛡️ Definição de Alertas (Thresholds)

- **Ação:** Configurei as regras de notificação para que o orçamento não fosse apenas um gráfico passivo.
- **Configuração:** Defini que, assim que o gasto real atingir 10% do total (US$ 1,00), um e-mail deve ser enviado imediatamente para meu endereço pessoal.

### 3. 🔍 Validação Final

- **Ação:** Revisei o sumário do orçamento. O console confirmou a ativação do rastreador, mostrando o consumo atual em 0%. Agora, qualquer recurso que eu esquecer de desligar será "delatado" pelo sistema antes que o custo se torne um problema.

---

## 📸 Evidências de Execução

### 1. Budget Overview: Painel geral de Budgets com o meu orçamento ativo e configurado

<img src="./assets/01-overview-aws-budgets.webp" alt="Budget Overview: Painel geral de Budgets com o meu orçamento ativo e configurado" width="100%">

### 2. Alert Threshold: Ajuste do limite de 10% para disparo do alerta real

<img src="./assets/02-edit-budget-step1.webp" alt="Alert Threshold: Ajuste do limite de 10% para disparo do alerta real" width="100%">

### 3. Notification Setup: Configuração das ações automáticas opcionais

<img src="./assets/03-edit-budget-step2.webp" alt="Notification Setup: Configuração das ações automáticas opcionais" width="100%">

### 4. Final Security Review: Revisão final dos parâmetros de proteção financeira

<img src="./assets/04-edit-budget-revisao.webp" alt="Final Security Review: Revisão final dos parâmetros de proteção financeira" width="100%">

---

## 💡 Principais Aprendizados

- **Nuvem não é On-Premise:** Em infraestrutura própria, um servidor ligado "não custa mais" no fim do mês. Na AWS, cada minuto conta. O Budget educa o arquiteto a ter uma mentalidade de economia (FinOps).
- **Segurança para Laboratórios:** Todo ambiente de estudo precisa de um teto financeiro. Isso evita que um erro técnico resulte em uma dívida financeira real.
- **Automação de Bloqueio:** Descobri que é possível configurar o Budgets para, além de enviar e-mail, disparar uma Lambda que desliga as instâncias automaticamente quando o custo atinge o teto (Shutdown preventivo).

---

## 💰 Consciência de Custos & Limpeza

| Recurso | Free Tier? | Custo Estimado |
|---------|-----------|----------------|
| AWS Budgets | ✅ Os 2 primeiros orçamentos são gratuitos vitaliciamente | $0,00 |

**Checklist de limpeza (Teardown):**

1. Recomenda-se **manter** um orçamento *Zero-Spend* ou de teto mensal ativo na conta (os dois primeiros budgets são gratuitos).
2. Caso queira remover o budget de teste, exclua-o em **Billing and Cost Management → Budgets**.

---

## 🔗 Referências

- [Managing Your Costs with AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)
- [Detecting Unusual Spend with AWS Cost Anomaly Detection](https://docs.aws.amazon.com/cost-management/latest/userguide/manage-ad.html)
- [AWS Well-Architected Cost Optimization Pillar](https://docs.aws.amazon.com/wellarchitected/latest/cost-optimization-pillar/welcome.html)
- [Artigo no Blog: Passo a Passo Técnico](https://labs.caiocesar.tec.br/post/criando-um-orcamento-na-aws-com-budgets-or-laboratorio-aws)

---

## 🏷️ Competências Demonstradas

`AWS Budgets` `Gestão de Custos` `FinOps` `Billing & Cost Explorer` `Alertas de E-mail` `🟢 Fundamental`

---

[← Voltar ao índice](../../../README.md)
