<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 04 — Amazon EC2 Auto Scaling e Application Load Balancer (ALB)

![Domain](https://img.shields.io/badge/Domain-Compute-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Intermedi%C3%A1rio-F59E0B?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%2B%20Script-232F3E?style=flat-square)

## 🚀 Resumo

Implementação de uma arquitetura web distribuída Multi-AZ com alta disponibilidade e escala horizontal automática. O laboratório substitui instâncias EC2 isoladas por um **Launch Template** padronizado, um **Auto Scaling Group (ASG)** que mantém a capacidade desejada e um **Application Load Balancer (ALB)** responsável por distribuir o tráfego HTTP apenas entre instâncias saudáveis.

---

## 💼 Caso de Uso Real

- **Indústria:** E-commerce / Portais de Notícias e Streaming
- **Problema:** Um portal web recebe tráfego baixo durante a madrugada, mas sofre picos abruptos de 100 para 100.000 requisições simultâneas durante eventos ou campanhas. Servidores estáticos atingem exaustão de CPU rapidamente, resultando em *timeouts* e indisponibilidade.
- **Solução:** Combinar **ALB + ASG** com **Launch Templates** versionados. O ASG provisiona novas instâncias automaticamente em múltiplas Zonas de Disponibilidade (AZs) conforme a demanda, enquanto o ALB realiza *Health Checks* contínuos e direciona o tráfego somente aos alvos íntegros.

---

## 🎯 Objetivos de Aprendizado

- Criar um **Launch Template** versionado com script de bootstrap via *User Data* utilizando IMDSv2.
- Provisionar um **Application Load Balancer (ALB)** *Internet-facing* com *Listener* HTTP e *Target Group* Multi-AZ.
- Configurar um **Auto Scaling Group (ASG)** com limites de capacidade (`Min: 2`, `Desired: 2`, `Max: 4`) integrado ao *Target Group*.
- Validar balanceamento de carga e resiliência observando a distribuição de requisições entre instâncias em AZs distintas.

---

## 🛠️ Serviços AWS Utilizados

| Serviço | Papel no Lab |
| --- | --- |
| **Amazon EC2** | Instâncias web stateless provisionadas e gerenciadas automaticamente pelo ASG. |
| **EC2 Launch Template** | Blueprint versionado contendo AMI, tipo de instância, Security Group e script *User Data*. |
| **EC2 Auto Scaling Group** | Mantém a capacidade desejada, substitui instâncias não saudáveis e escala horizontalmente. |
| **Application Load Balancer** | Balanceador Layer 7 (HTTP/HTTPS) com *Health Checks* e roteamento Multi-AZ. |

---

## 🏗️ Arquitetura da Solução

<div align="center">
  <img src="./assets/architecture-auto-scaling-alb.webp" alt="Arquitetura Multi-AZ com Application Load Balancer e EC2 Auto Scaling Group" width="700">
</div>

---

## 🔒 Segurança & Well-Architected

- **Controles aplicados no lab:**
  - Script [src/user-data.sh](./src/user-data.sh) consulta metadados da instância exclusivamente via **IMDSv2** (`X-aws-ec2-metadata-token`), mitigando ataques SSRF.
  - Limite máximo de instâncias (`Max: 4`) atua como guardrail de FinOps contra escalonamento descontrolado.
  - Alta disponibilidade Multi-AZ com *self-healing* automático baseado em *Health Checks* do ALB.
- **Endurecimento para produção (Production Hardening):**
  - Posicionar as instâncias do ASG exclusivamente em **subnets privadas** (sem IP público), expondo apenas o ALB em subnets públicas.
  - Restringir o *Inbound* do Security Group das EC2 para aceitar tráfego **somente do Security Group do ALB** (encadeamento de SGs), nunca de `0.0.0.0/0`.
  - Terminar **HTTPS (TLS 1.3)** no ALB com certificado gerenciado no **AWS Certificate Manager (ACM)**, redirecionando HTTP (80) para HTTPS (443) e acoplando **AWS WAF**.

---

## 🖥️ Etapas do Laboratório

### 1. 📋 Criação do Launch Template

- **Ação:** Criei um *Launch Template* versionado definindo AMI Amazon Linux 2023, tipo `t3.micro` e o script de inicialização *User Data*.
- **Automação:** O script instala o Apache (`httpd`) e renderiza dinamicamente `Instance ID`, `Availability Zone` e `hostname` via IMDSv2.
- **Código fonte:** [src/user-data.sh](./src/user-data.sh).

### 2. ⚖️ Configuração do Application Load Balancer (ALB)

- **Ação:** Provisionei um ALB *Internet-facing* distribuído em pelo menos duas Zonas de Disponibilidade.
- **Target Group:** Criei um *Target Group* HTTP na porta `80` com *Health Check* configurado em `/index.html`.

### 3. 📈 Orquestração do Auto Scaling Group (ASG)

- **Ação:** Associei o *Launch Template* ao *Target Group* do ALB através do Auto Scaling Group.
- **Política de Capacidade:**
  - **Desired:** `2` instâncias ativas.
  - **Minimum:** `2` instâncias para garantir redundância Multi-AZ.
  - **Maximum:** `4` instâncias como teto de custo e escala.

### 4. 🧪 Validação do Balanceamento de Carga

- **Ação:** Acessei o *DNS Name* público do ALB via navegador e realizei múltiplas requisições.
- **Resultado:** O ALB alternou o tráfego entre o Servidor 01 e o Servidor 02 em Zonas de Disponibilidade distintas, comprovando distribuição de carga ativa.

---

## 📸 Evidências de Execução

### 1. Resposta servida pelo Servidor 01 através do DNS do ALB

<img src="./assets/01-alb-server-1.webp" alt="Navegador exibindo resposta HTTP servida pelo Servidor 01 via DNS do ALB" width="100%">

### 2. Balanceamento alternando a requisição para o Servidor 02 em outra AZ

<img src="./assets/02-alb-server-2.webp" alt="Navegador exibindo resposta HTTP roteada pelo ALB para o Servidor 02" width="100%">

> [!IMPORTANT]
> Alguns identificadores de conta e rede foram mascarados por boas práticas de segurança.

---

## 💡 Principais Aprendizados

- **Separação entre escala e roteamento:** O ASG gerencia o ciclo de vida computacional, enquanto o ALB abstrai o dinamismo de IPs privados por trás de um único endpoint DNS resiliente.
- **Auto-recuperação (Self-Healing):** Ao detectar falhas nos *Health Checks* do ALB, o ASG drena conexões, encerra a instância degradada e provisiona uma substituta sem intervenção manual.
- **Launch Templates sobre Launch Configurations:** *Launch Templates* oferecem versionamento imutável, suporte a instâncias Spot/On-Demand mistas e configurações avançadas como IMDSv2 obrigatório.

---

## 💰 Consciência de Custos & Limpeza

| Recurso | Free Tier? | Custo Estimado |
| --- | --- | --- |
| EC2 (`t3.micro` × 2–4) | ✅ 750h/mês (12 meses) | $0,00 |
| Application Load Balancer | ✅ 750h/mês + 15 LCUs (12 meses) | $0,00 |
| **Total Estimado** | | **$0,00** |

**Checklist de limpeza (Teardown):**

1. Excluir o **Auto Scaling Group** primeiro (encerra automaticamente as instâncias EC2 vinculadas).
2. Excluir o **Application Load Balancer** e o **Target Group**.
3. Remover o **Launch Template** e os **Security Groups** criados no lab.

---

## 🔗 Referências

- [Amazon EC2 Auto Scaling User Guide](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html)
- [Application Load Balancers — Elastic Load Balancing](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/introduction.html)
- [Launch Instances from a Launch Template](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-launch-templates.html)
- [Use IMDSv2 — Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html)

---

## 🏷️ Competências Demonstradas

`Auto Scaling Group` `ALB` `Launch Template` `Multi-AZ` `Alta Disponibilidade` `Health Check` `Horizontal Scaling` `IMDSv2` `🟡 Intermediário`

---

[← Voltar ao índice](../../../README.md)
