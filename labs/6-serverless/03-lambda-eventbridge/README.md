<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 03 — Automação com Lambda e EventBridge (Terminador de EC2)

## 🚀 Resumo
Governança de Custos e Automação (FinOps): Neste laboratório, implementei uma solução de orquestração de infraestrutura totalmente automatizada. Desenvolvi um script em **Python (Boto3)** rodando no **AWS Lambda** para identificar e encerrar instâncias EC2 que estejam ligadas. Configurei o **Amazon EventBridge** para atuar como um agendador (Cron-job), disparando essa rotina periodicamente para garantir que ambientes de teste não fiquem ligados fora do horário comercial, eliminando custos desnecessários com recursos ociosos.

---

## 💼 Caso de Uso Real
- **Indústria:** Cloud Governance e FinOps Corporativo
- **Problema:** Em um departamento de QA, desenvolvedores sobem dezenas de instâncias EC2 todos os dias para testes rápidos. O problema recorrente era que, ao final do expediente ou antes do fim de semana, muitos esqueciam de desligar os servidores. Isso gerava cobranças pesadas de servidores rodando 100% ociosos por dias seguidos.
- **Solução:** Criei um "Script Faxineiro". Configurei uma Lambda com permissões específicas para listar e encerrar instâncias. Utilizei o **Amazon EventBridge** para criar uma regra de agendamento que dispara todas as noites às 20:00 (ou a cada 1 minuto para testes). A automação varre a região, encontra as instâncias ligadas e as desliga automaticamente. O resultado foi uma redução drástica na conta mensal de AWS da empresa, sem depender da memória dos engenheiros.

---

## 🎯 Objetivos de Aprendizado

- Aplicar o princípio de **Least Privilege** criando uma policy IAM que permite apenas `Describe` e `Terminate` em instâncias EC2.
- Desenvolver scripts de automação utilizando a biblioteca **Boto3 (SDK AWS para Python)**.
- Manipular listas de recursos retornadas em formato JSON para filtragem de instâncias por status.
- Configurar agendamentos automáticos utilizando expressões Cron no **Amazon EventBridge**.
- Ajustar configurações de performance da Lambda (como o `Timeout`) para lidar com loops de múltiplos recursos.
- Validar a automação monitorando a transição de estado da EC2 de "Running" para "Shutting-down" sem intervenção manual.

---

## 🛠️ Serviços AWS Utilizados

| Serviço | Papel no Lab |
|---------|-------------|
| **AWS Lambda** | Execução da lógica de automação em Python. |
| **Amazon EventBridge** | Gatilho de agendamento (Schedule) para disparar a função. |
| **AWS IAM** | Role de execução com permissões restritas para gerenciar EC2. |
| **Amazon EC2** | Recursos alvo da automação de desligamento. |

---

## 🏗️ Arquitetura de Automação de Custo

<div align="center">
  <img src="./assets/architecture-lambda-eventbridge.drawio.png" alt="Arquitetura de Automação de Custo" width="700">
</div>

---

## 🖥️ Etapas do Laboratório

### 1. ⚙️ Criação da Role de Execução (IAM)
- **Ação:** Criei uma Policy personalizada com permissões de `ec2:DescribeInstances` e `ec2:TerminateInstances`.
- **Propósito:** Garantir que a Lambda tenha poder apenas para desligar máquinas, sem permissão para criar novos recursos ou acessar outros serviços sensíveis.

### 2. 🛡️ Desenvolvimento do Script (Lambda)
- **Ação:** Desenvolvi o código em Python 3.12 usando o handler padrão da Lambda. 
- **Lógica:** O script filtra todas as instâncias que estão com o `State` igual a `running` e extrai seus `InstanceIds`. Em seguida, envia o comando de finalização para todos os IDs encontrados de uma só vez.
- **Ajuste:** Aumentei o `Timeout` da função para garantir que ela tenha tempo de processar a lista caso existam muitas instâncias.
> 📄 **Ver código fonte:** [src/lambda_function.py](./src/lambda_function.py).

### 3. 🔍 Configuração do Agendamento (EventBridge)
- **Ação:** Criei uma regra no EventBridge do tipo "Schedule".
- **Expressão:** Utilizei uma expressão cron para desligamento diário ou uma taxa de "1 minute" para validar o funcionamento do laboratório em tempo real.

### 4. 🧰 Validação Prática
- **Teste:** Liguei manualmente uma instância EC2 "t2.micro". 
- **Resultado:** Esperei o gatilho do EventBridge e observei via console do EC2 a instância mudando automaticamente para o estado de encerramento, validando o sucesso da automação.

---

## 📸 Evidências de Execução

### 1. Lista de Políticas do IAM
<img src="./assets/01-iam-policies-list.png" width="100%">

### 2. Editor de JSON da Policy
<img src="./assets/02-policy-json-editor.png" width="100%">

### 3. Política Criada com Sucesso
<img src="./assets/03-policy-created-success.png" width="100%">

### 4. Detalhes da Política IAM
<img src="./assets/04-policy-details.png" width="100%">

### 5. Lista de Roles do IAM
<img src="./assets/05-iam-roles-list.png" width="100%">

### 6. Criação de Role: Entidade Confiável
<img src="./assets/06-create-role-trusted-entity.png" width="100%">

### 7. Criação de Role: Adicionando Permissões
<img src="./assets/07-create-role-add-permissions.png" width="100%">

### 8. Criação de Role: Revisão
<img src="./assets/08-create-role-review.png" width="100%">

### 9. Detalhes da Role Criada
<img src="./assets/09-role-created-details.png" width="100%">

### 10. Criação da Função Lambda
<img src="./assets/10-lambda-create-function.png" width="100%">

### 11. Configurações da Função Lambda
<img src="./assets/11-lambda-function-config.png" width="100%">

### 12. Função Lambda Criada
<img src="./assets/12-lambda-function-created.png" width="100%">

### 13. Edição do Timeout da Lambda
<img src="./assets/13-lambda-edit-timeout.png" width="100%">

### 14. Edição do Handler da Lambda
<img src="./assets/14-lambda-edit-handler.png" width="100%">

### 15. EventBridge: Adicionando Gatilho (Trigger)
<img src="./assets/15-eventbridge-add-trigger.png" width="100%">

### 16. Configuração da Regra do EventBridge
<img src="./assets/16-eventbridge-rule-config.png" width="100%">

### 17. Visão Geral da Lambda: Gatilho Ativo
<img src="./assets/17-lambda-overview-trigger-active.png" width="100%">

### 18. Detalhes do Gatilho da Lambda
<img src="./assets/18-lambda-trigger-details.png" width="100%">

## 💡 Principais Aprendizados

- **Granularidade IAM:** Entendi que dar `AdministratorAccess` para uma Lambda é um risco de segurança enorme. Através de permissões pontuais, limitei o "raio de explosão" de qualquer erro no código.
- **Automação vs Manutenção Manual:** O EventBridge elimina a necessidade de manter servidores dedicados de scripts (como um servidor Jenkins ou Bastion com Crontab). É uma solução nativa, barata e sem servidor.
- **Tratamento de Coleções com Boto3:** Aprendi a iterar sobre listas complexas de dicionários JSON retornadas pela API da AWS, extraindo apenas os dados necessários para a ação final.

---

## 💰 Consciência de Custos

| Recurso | Free Tier? | Custo Estimado |
|---------|-----------|----------------|
| AWS Lambda | ✅ 1 Milhão de invocações gratuitas/mês | $0,00 |
| Amazon EventBridge | ✅ 1 Milhão de eventos de agendamento/mês | $0,00 |
| **Total Estimado** | | **$0,00** |

---

## 🏷️ Competências Demonstradas

`AWS Lambda` `Amazon EventBridge` `Cron Jobs` `FinOps (Custos)` `Boto3 Scripting` `EC2 Automation` `🔴 Avançado`

---

[← Voltar ao índice](../../../README.md)
