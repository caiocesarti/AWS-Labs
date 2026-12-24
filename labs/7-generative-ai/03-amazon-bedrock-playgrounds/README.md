<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 03 — Explorando os Playgrounds do Amazon Bedrock

![Domain](https://img.shields.io/badge/Domain-Generative%20AI-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Fundamental-22C55E?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On-232F3E?style=flat-square)

## 🚀 Resumo

Avaliação prática de *Foundation Models (FMs)* utilizando os **Playgrounds do Amazon Bedrock**. O laboratório cobre ajuste de hiperparâmetros de inferência (`Temperature`, `Top P`, `Top K`, `Max Tokens`), comparação paralela de modelos via **Compare Mode** e criação, teste com variáveis (`{{product}}`) e publicação de versões imutáveis no **Bedrock Prompt Management**.

---

## 💼 Caso de Uso Real

- **Indústria:** Atendimento ao Cliente / IA Generativa
- **Problema:** Uma equipe de produto precisa selecionar o melhor LLM para um assistente de atendimento ao cliente equilibrando qualidade de resposta, latência e custo por milhão de tokens, sem possuir um método padronizado de comparação e versionamento de prompts.
- **Solução:** Utilizar o **Amazon Bedrock** como plataforma centralizada de experimentação: comparar modelos lado a lado no *Compare Mode*, calibrar hiperparâmetros de determinismo/criatividade e desacoplar prompts do código da aplicação com versões imutáveis no **Prompt Management**.

---

## 🎯 Objetivos de Aprendizado

- Avaliar modelos de fundação nos **Playgrounds do Amazon Bedrock**.
- Calibrar hiperparâmetros de inferência (`Temperature`, `Top P`, `Top K`, `Maximum output tokens`).
- Comparar respostas de múltiplos LLMs em paralelo utilizando o **Compare Mode**.
- Criar templates reutilizáveis com variáveis dinâmicas (`{{product}}`) no **Prompt Builder**.
- Publicar versões imutáveis de prompts prontas para invocação programática via API/SDK.

---

## 🛠️ Serviços AWS Utilizados

| Serviço | Papel no Lab |
| --- | --- |
| **Amazon Bedrock** | Plataforma gerenciada para acesso, avaliação e comparação de Foundation Models (FMs). |
| **Bedrock Prompt Management** | Criação, parametrização com variáveis e versionamento imutável de prompts. |

---

## 🏗️ Arquitetura da Solução

<div align="center">
  <img src="./assets/01-architecture.webp" alt="Arquitetura de avaliação de modelos e gerenciamento de prompts no Amazon Bedrock" width="750">
</div>

O fluxo centraliza experimentação e governança no **Amazon Bedrock**:

1. **Explorar e Avaliar:** Testes interativos e paralelos de múltiplos Foundation Models nos Playgrounds.
2. **Prompts e Versões:** Parametrização e publicação de versões imutáveis desacopladas do backend da aplicação.

---

## 🔒 Segurança & Well-Architected

- **Controles aplicados no lab:**
  - Prompts são mantidos e versionados como artefatos imutáveis (*Version 1*), evitando mutações silenciosas em produção e permitindo rollback imediato.
  - Dados enviados ao Amazon Bedrock não são utilizados pela AWS ou pelos provedores de modelos para treinar modelos base.
- **Endurecimento para produção (Production Hardening):**
  - Acoplar **Amazon Bedrock Guardrails** (filtros de PII, tópicos negados, proteção contra *prompt injection* e verificação de *grounding*).
  - Habilitar **Model Invocation Logging** (CloudWatch Logs / S3 com KMS) e invocar o Bedrock via **AWS PrivateLink (Interface VPC Endpoint)** com políticas IAM restritas aos ARNs específicos dos modelos aprovados (`bedrock:InvokeModel`).

---

## 🖥️ Etapas do Laboratório

### 1. 🎛️ Playground e Ajuste de Hiperparâmetros

- **Ação:** Acessei o *Chat Playground* e testei o impacto prático de `Temperature`, `Top P`, `Top K` e `Maximum output tokens` na precisão e variabilidade das respostas.

### 2. ⚖️ Modo de Comparação (Compare Mode)

- **Ação:** Ativei o *Compare Mode* e submeti prompts idênticos de atendimento ao cliente simultaneamente a dois modelos distintos (ex.: Amazon Nova 2 Lite e Meta Llama 3), avaliando coesão, formato e relação custo-benefício.

### 3. 🧩 Prompt Builder e Variáveis Dinâmicas

- **Ação:** Criei o prompt `CustomerServiceDemo` no *Prompt Management* definindo instruções sistêmicas claras e introduzindo a variável `{{product}}` para reutilização parametrizada.

### 4. 📦 Teste e Publicação de Versão Imutável

- **Ação:** Executei testes substituindo `{{product}}` por `laptop`, validei a conversa gerada em 5 turnos e publiquei a **Version 1** imutável pronta para consumo via API.

---

## 📸 Evidências de Execução

<details>
<summary><b>📸 Expandir todas as 8 evidências de execução</b></summary>

### 1. Chat Playground do Amazon Bedrock em execução

<img src="./assets/02-playground.webp" alt="Interface do Chat Playground do Amazon Bedrock gerando resposta" width="100%">

### 2. Ajuste de hiperparâmetros de inferência (Temperature, Top P, Max Tokens)

<img src="./assets/03-hyperparameters.webp" alt="Painel de ajuste de hiperparâmetros no Amazon Bedrock Playground" width="100%">

### 3. Comparação lado a lado de dois LLMs no Compare Mode

<img src="./assets/04-compare-mode.webp" alt="Amazon Bedrock Compare Mode exibindo respostas paralelas de dois modelos" width="100%">

### 4. Criação do template no Prompt Management

<img src="./assets/05-prompt-management.webp" alt="Console do Amazon Bedrock Prompt Management criando o prompt CustomerServiceDemo" width="100%">

### 5. Definição da variável dinâmica `{{product}}` no Prompt Builder

<img src="./assets/06-prompt-variables.webp" alt="Prompt Builder configurado com variável dinâmica product" width="100%">

### 6. Execução de teste parametrizado com o valor `laptop`

<img src="./assets/07-prompt-test.webp" alt="Teste interativo do prompt com variável preenchida no Bedrock" width="100%">

### 7. Publicação da Version 1 imutável no Prompt Management

<img src="./assets/08-prompt-version.webp" alt="Publicação da Version 1 imutável no Amazon Bedrock Prompt Management" width="100%">

### 8. Resultado final validado com versão publicada ativa

<img src="./assets/09-final-result.webp" alt="Resultado final do teste confirmando Version 1 publicada no Bedrock" width="100%">

</details>

> [!IMPORTANT]
> Identificadores de conta foram mascarados nas capturas por boas práticas de segurança.

---

## 💡 Principais Aprendizados

- **Hiperparâmetros moldam determinismo vs. criatividade:** Calibrar *Temperature* e *Top-P* altera significativamente a previsibilidade das respostas — essencial antes de promover prompts a produção.
- **Compare Mode acelera decisões de FinOps em IA:** Avaliar qualidade lado a lado evita pagar por modelos frontier em tarefas que modelos leves resolvem com latência menor.
- **Prompt Management desacopla IA do deploy de backend:** Versionar prompts separadamente permite evoluir comportamento e executar rollbacks sem redeploy da aplicação.

---

## 💰 Consciência de Custos & Limpeza

| Recurso | Modelo de Cobrança | Estimativa |
| --- | --- | --- |
| Amazon Bedrock (Playgrounds) | Pay-as-you-go por milhões de tokens de entrada/saída | ~$0,05 – $0,50 |
| Prompt Management | Gratuito para gerenciar (cobra apenas inferência) | $0,00 |
| **Total Estimado** | | **<$1,00** |

**Checklist de limpeza (Teardown):**

1. Excluir prompts e versões de teste criados no **Bedrock Prompt Management** (opcional, sem custo ocioso).
2. Confirmar que não há *Provisioned Throughput* ativo na conta.

---

## 🔗 Referências

- [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
- [Inference Parameters for Foundation Models](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-parameters.html)
- [Prompt Management in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management.html)
- [Amazon Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html)
- [Artigo no Blog: Explorando os Playgrounds do Amazon Bedrock](https://labs.caiocesar.tec.br/post/explorando-os-playgrounds-do-amazon-bedrock)

---

## 🏷️ Competências Demonstradas

`Amazon Bedrock` `Generative AI` `LLM Evaluation` `Prompt Engineering` `Prompt Management` `Hyperparameters Tuning` `🟢 Fundamental`

---

[← Voltar ao índice](../../../README.md)
