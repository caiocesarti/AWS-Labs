<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 07 — Auditoria Básica de Identidade e Ambiente AWS

![Domain](https://img.shields.io/badge/Domain-Security%20%26%20Compliance-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Intermedi%C3%A1rio-F59E0B?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%28Audit%29-232F3E?style=flat-square)

## 🚀 Resumo

Auditoria de Arquitetura e Validação de Conformidade: Neste laboratório, realizei uma imersão focada na extração de evidências de segurança e controles de rede. Simulei as ações de um analista de segurança, cobrindo a verificação de identidades via IAM Simulator, avaliação de regras de firewall (Security Groups), checagem de ACLs de rede (VPC NACLs) e análise forense através de logs do CloudTrail armazenados no S3.

---

## 💼 Caso de Uso Real

- **Indústria:** Governança, Risco e Compliance (GRC)
- **Problema:** Um fundo de investimento iniciou uma auditoria técnica (Due Diligence) em uma startup antes de comprá-la. Eles precisavam de provas de que as bases de dados críticas não estavam expostas à internet e de que os desenvolvedores não tinham permissão para apagar recursos de produção por conta própria.
- **Solução:** Como arquiteto, conduzi a auditoria provendo evidências formais. Utilizei o **IAM Policy Simulator** para provar que o usuário `User-1` está impossibilitado de deletar grupos ou bancos de dados. Mapeei os **Security Groups** e as **NACLs** da VPC para atestar que apenas portas específicas da administração estão abertas. Por fim, extraí os logs brutos do **AWS CloudTrail** direto do S3 para mostrar o histórico completo de ações na conta, garantindo a transparência e segurança exigidas pelos compradores.

---

## 🎯 Objetivos de Aprendizado

- Consolidar a extração de evidências analisando permissões de usuários no **AWS IAM**.
- Validar bloqueios de segurança em tempo real usando o **IAM Policy Simulator**.
- Inspecionar firewalls de host através dos **Security Groups** do Amazon EC2.
- Mapear barreiras de sub-rede utilizando as **NACLs (Network Access Control Lists)** da VPC.
- Rastrear e analisar chamadas de API extraindo arquivos JSON brutos do **AWS CloudTrail**.
- Garantir a integridade dos logs de auditoria armazenados no **Amazon S3**.

---

## 🛠️ Serviços AWS Utilizados

| Serviço | Papel no Lab |
|---------|-------------|
| **AWS IAM** | Validação de políticas e simulação de acessos (Policy Simulator). |
| **Amazon EC2** | Alvo das inspeções de firewall e regras de acesso. |
| **Amazon VPC** | Análise de isolamento lógico de rede e regras de NACL. |
| **AWS CloudTrail** | Gravação e rastreio de todos os eventos de gestão da conta. |
| **Amazon S3** | Armazenamento de longa duração para os arquivos compactados de log. |

---

## 🏗️ Arquitetura da Solução

<div align="center">
  <img src="./assets/architecture-aws-basic-audit.drawio.webp" alt="Arquitetura de Auditoria de Redes e Identidade" width="700">
</div>

---

## 🔒 Segurança & Well-Architected

- **Controles aplicados no lab:**
  - Auditoria sistemática em 3 camadas: **Identidade (IAM Users/Policies/MFA)**, **Perímetro de Rede (VPC/Security Groups)** e **Logs Forenses (CloudTrail/S3)**.
  - Identificação de anti-padrões comuns como políticas permissivas (`*`), portas administrativas expostas (`0.0.0.0/0`) e lacunas de logging.
- **Endurecimento para produção (Production Hardening):**
  - Automatizar auditorias contínuas com **AWS Security Hub** (padrões CIS AWS Foundations e AWS Foundational Security Best Practices), **AWS Config** e **Amazon GuardDuty**.
  - Integrar **IAM Access Analyzer** e remediação automatizada via **EventBridge + SSM Automation**.

---

## 🖥️ Etapas do Laboratório

### 1. ⚙️ Auditoria de Identidade (IAM)

- **Ação:** Avaliei as restrições do perfil `user-1`. Em vez de ler centenas de linhas de JSON, processei um teste no simulador para confirmar que o usuário recebe um "Denied" ao tentar deletar recursos, provando a eficácia das políticas.

### 2. 🛡️ Auditoria de Firewall e Rede (VPC/EC2)

- **Ação:** Inspecionei os Security Groups para garantir que protocolos sensíveis (como SSH) estavam limitados apenas aos IPs da empresa.
- **Validação:** Verifiquei as NACLs da VPC para atestar uma segunda camada de bloqueio (stateless) que impede o tráfego de saída não autorizado, reforçando o isolamento dos bancos de dados.

### 3. 🔍 Extração Forense de Logs (S3/CloudTrail)

- **Ação:** Resgatei manualmente os arquivos `.json.gz` armazenados no bucket S3 da auditoria.
- **Análise:** Abri os arquivos brutos para validar a origem (IP, usuário e timestamp) das chamadas de API, gerando o relatório final que comprova a rastreabilidade total do ambiente.

---

## 📸 Evidências de Execução

<details>
<summary><b>📸 Expandir todas as 8 evidências de execução</b></summary>

### 1. Auditoria de Identidade: Validação de restrições via IAM Policy Simulator

<img src="./assets/IAM-Policy-Simulator.webp" alt="Auditoria de Identidade: Validação de restrições via IAM Policy Simulator" width="100%">

### 2. Auditoria de Rede: Inspeção de regras de entrada no Security Group

<img src="./assets/Acls-Inbound.webp" alt="Auditoria de Rede: Inspeção de regras de entrada no Security Group" width="100%">

### 3. Controle de Acesso: Configuração de NACLs atuando na sub-rede

<img src="./assets/acls-VPC-Console.webp" alt="Controle de Acesso: Configuração de NACLs atuando na sub-rede" width="100%">

### 4. Inventário de Recursos: Detalhes do volume EBS associado à instância

<img src="./assets/Volume-details-EC2.webp" alt="Inventário de Recursos: Detalhes do volume EBS associado à instância" width="100%">

### 5. Monitoramento: Métricas de performance e saúde no CloudWatch

<img src="./assets/Metrics-CloudWatch.webp" alt="Monitoramento: Métricas de performance e saúde no CloudWatch" width="100%">
<img src="./assets/Metrics-CloudWatch-instance.webp" alt="Monitoramento: Métricas de performance e saúde no CloudWatch" width="100%">

---

### 6. Rastreabilidade: Detalhes da trilha de auditoria do CloudTrail

<img src="./assets/Trail-details-CloudTrail.webp" alt="Rastreabilidade: Detalhes da trilha de auditoria do CloudTrail" width="100%">

### 7. Armazenamento Forense: Logs brutos e compactados salvos no S3

<img src="./assets/logs-S3-bucket-S3.webp" alt="Armazenamento Forense: Logs brutos e compactados salvos no S3" width="100%">

</details>

---

## 💡 Principais Aprendizados

- **Defesa em Profundidade:** Entendi que um bom Security Group não anula a necessidade de uma NACL forte. Se um erro humano abrir o firewall do servidor, a regra da rede (VPC) ainda pode bloquear o ataque.
- **Rastreabilidade é Lei:** Sem logs íntegros no S3, investigações de "quem apagou o quê" são baseadas apenas em suposições. O CloudTrail fornece a prova irrefutável necessária para compliance legal.
- **Simulador de Políticas:** O IAM Simulator economiza horas de "tentativa e erro". Ele permite prever o comportamento de permissões complexas antes mesmo de liberar o acesso ao usuário final.

---

## 💰 Consciência de Custos & Limpeza

| Recurso | Free Tier? | Custo Estimado |
|---------|-----------|----------------|
| IAM Policy Simulator | ✅ Gratuito | $0,00 |
| AWS CloudTrail | ✅ Primeira trilha gratuita | $0,00 |
| Amazon VPC | ✅ Configuração de rede gratuita | $0,00 |

**Checklist de limpeza (Teardown):**

1. Laboratório focado em inspeção e auditoria (read-only); verifique apenas se nenhum recurso temporário de teste permaneceu ativo na conta.

---

## 🔗 Referências

- [AWS Security Hub User Guide](https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub.html)
- [AWS IAM Access Analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html)
- [AWS Well-Architected Security Pillar](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html)
- [Artigo no Blog: Passo a Passo Técnico](https://labs.caiocesar.tec.br/post/auditoria-de-identidade-e-ambiente-aws-or-laboratorio-aws)

---

## 🏷️ Competências Demonstradas

`IAM Policy Simulator` `VPC NACL` `Security Groups` `AWS CloudTrail` `Auditoria de Segurança` `S3 Log Analytics` `🟡 Intermediário`

---

[← Voltar ao índice](../../../README.md)
