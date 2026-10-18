<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 07 — Auditoria Básica de Identidade e Ambiente AWS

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

## 🏗️ Arquitetura de Validação de Auditoria

<div align="center">
  <img src="./assets/architecture-aws-basic-audit.drawio.png" alt="Arquitetura de Auditoria de Redes e Identidade" width="700">
</div>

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

### 1. Auditoria de Identidade: Validação de restrições via IAM Policy Simulator
<img src="./assets/IAM-Policy-Simulator.png" width="100%">

### 2. Auditoria de Rede: Inspeção de regras de entrada no Security Group
<img src="./assets/Acls-Inbound.png" width="100%">

### 3. Controle de Acesso: Configuração de NACLs atuando na sub-rede
<img src="./assets/acls-VPC-Console.png" width="100%">

### 4. Inventário de Recursos: Detalhes do volume EBS associado à instância
<img src="./assets/Volume-details-EC2.png" width="100%">

### 5. Monitoramento: Métricas de performance e saúde no CloudWatch
<img src="./assets/Metrics-CloudWatch.png" width="100%">
<img src="./assets/Metrics-CloudWatch-instance.png" width="100%">

---

### 6. Rastreabilidade: Detalhes da trilha de auditoria do CloudTrail
<img src="./assets/Trail-details-CloudTrail.png" width="100%">

### 7. Armazenamento Forense: Logs brutos e compactados salvos no S3
<img src="./assets/logs-S3-bucket-S3.png" width="100%">

## 💡 Principais Aprendizados

- **Defesa em Profundidade:** Entendi que um bom Security Group não anula a necessidade de uma NACL forte. Se um erro humano abrir o firewall do servidor, a regra da rede (VPC) ainda pode bloquear o ataque.
- **Rastreabilidade é Lei:** Sem logs íntegros no S3, investigações de "quem apagou o quê" são baseadas apenas em suposições. O CloudTrail fornece a prova irrefutável necessária para compliance legal.
- **Simulador de Políticas:** O IAM Simulator economiza horas de "tentativa e erro". Ele permite prever o comportamento de permissões complexas antes mesmo de liberar o acesso ao usuário final.

---

## 💰 Consciência de Custos

| Recurso | Free Tier? | Custo Estimado |
|---------|-----------|----------------|
| IAM Policy Simulator | ✅ Gratuito | $0,00 |
| AWS CloudTrail | ✅ Primeira trilha gratuita | $0,00 |
| Amazon VPC | ✅ Configuração de rede gratuita | $0,00 |

---

## 🏷️ Competências Demonstradas

`IAM Policy Simulator` `VPC NACL` `Security Groups` `AWS CloudTrail` `Auditoria de Segurança` `S3 Log Analytics` `🟡 Intermediário`

---

[← Voltar ao índice](../../../README.md)
