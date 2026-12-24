<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 02 — Explorando a AWS com o Amazon EC2

![Domain](https://img.shields.io/badge/Domain-Compute-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Fundamental-22C55E?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%2B%20CLI-232F3E?style=flat-square)

## 🚀 Resumo

Provisionamento automatizado de infraestrutura (`IaaS`) utilizando abordagens gráficas (Console) e programáticas (CloudShell/CLI). Este laboratório demonstra que um servidor web pode ser lançado com configurações idênticas, seja via cliques de interface ou codificado através de parâmetros em linha de comando bash (Base64).

---

## 💼 Caso de Uso Real

- **Indústria:** Engenharia de Sistemas / DevOps
- **Problema:** Desenvolvedores precisam subir dezenas de instâncias descartáveis por semana para testar novos pacotes. Fazer isso manualmente no console toma 15 minutos por tentativa, gerando erros manuais como esquecer de injetar script ou esquecer de abrir a porta 80.
- **Solução:** O uso do AWS CloudShell como bastião CLI elimina o uso repetitivo do console. Com um único comando `aws ec2 run-instances`, injetando o User Data pré-fabricado em Base64, é garantida a replicação exata do servidor em segundos, com infraestrutura codificável e auditável.

---

## 🎯 Objetivos de Aprendizado

- **Provisionar instâncias EC2** utilizando o console da AWS.
- Configurar acesso HTTP a servidores web através de **Security Groups**.
- Criar e gerenciar um **Par de Chaves (Key Pair)** para acesso seguro.
- Automatizar a inicialização do servidor com um script em bash (**User Data**).
- Utilizar o terminal do **AWS CloudShell** para provisionar instâncias via CLI puro.
- Entender o ciclo de vida da instância e as boas práticas de destruição de recursos.

---

## 🛠️ Serviços AWS Utilizados

| Serviço | Papel no Lab |
|---------|-------------|
| **Amazon EC2** | Provedor de capacidade computacional virtual (servidores web). |
| **AWS CloudShell** | Emulador de terminal baseado em navegador, pré-autenticado para uso ágil da AWS CLI. |
| **Amazon VPC** | Hospedagem central de rede isolada onde operam os Security Groups. |

---

<div align="center">
  <img src="./assets/architecture-ec2-console-cloudshell.drawio.webp" alt="Arquitetura da Solução" width="700">
</div>

---

## 🏗️ Arquitetura da Solução

```mermaid
graph LR
    CS["AWS CloudShell / CLI"] -->|Resolve AL2023 AMI| SSM["SSM Parameter Store"]
    CS -->|Create SG + RunInstances| EC2["Amazon EC2 (t3.micro / IMDSv2)"]
    SG["Security Group (HTTP 80)"] -->|Protects| EC2
    UD["User Data Bootstrap"] -.->|Installs httpd| EC2
    USER["Client Browser"] -->|HTTP :80| SG

    style CS fill:#232f3e,stroke:#ff9900,stroke-width:2px,color:#fff
    style EC2 fill:#ff9900,stroke:#232f3e,stroke-width:2px,color:#fff
    style SSM fill:#3b48cc,stroke:#232f3e,stroke-width:2px,color:#fff
```

---

## 🔒 Segurança & Well-Architected

- **Controles aplicados no lab:**
  - Execução via **AWS CloudShell** elimina a necessidade de armazenar Access Keys estáticas em estações locais.
  - Script [src/cloudshell-commands.sh](./src/cloudshell-commands.sh) consulta dinamicamente a AMI AL2023 mais recente via **SSM Parameter Store**, impõe **IMDSv2** (`HttpTokens=required`) e criptografia no volume EBS raiz (`Encrypted: true`).
- **Endurecimento para produção (Production Hardening):**
  - Restringir o CIDR HTTP (`ALLOWED_HTTP_CIDR`) ou posicionar a instância em subnet privada atrás de um ALB com HTTPS (ACM) e WAF.
  - Evitar provisionamento imperativo via CLI em produção; adotar IaC declarativo (Terraform) com revisão por PR e scanner Checkov/Trivy.

---

## 🖥️ Etapas do Laboratório

### 1. 🖱️ EC2 pelo Console (Interface Gráfica)

- **Ação:** Provisionei manualmente um servidor `t2.micro` rodando Amazon Linux 2 AMI.
- **Configuração:** Gerei um *Key Pair* em `.pem` e apliquei uma abertura na interface do Security Group (`HTTP` porta 80).
- **Automação:** Injetei um `User Data` em formato Shell Script para habilitar e iniciar o `httpd` de maneira imperceptível.

> 💡 *Validação:* Após os testes de status finalizarem 2/2, o IP público acessado renderiza com sucesso a página "Olá do seu servidor web!".

### 2. 💻 EC2 pelo AWS CloudShell (Linha de Comando)

- **Ação:** Em vez da interface gráfica, acessei o CloudShell hospedando explicitamente credenciais ativas na mesma conta AWS.
- **Configuração:** Criei o Security Group correspondente, apliquei regras na porta 80 e lancei a instância consumindo diretamente a API da AWS CLI.
- **Automação CLI:** Pelo fato do Bash legível ser complexo como parâmetro direto de injeção em APIs JSON, formatei meu script como uma payload `Base64` utilizando ferramentas nativas embutidas provendo resultados no formato parameter `run-instances`.

> 📄 **Script CLI completo com base64:** [src/cloudshell-commands.sh](./src/cloudshell-commands.sh).

### 3. 🧹 Limpeza Sistemática de Recursos (Cleanup)

- **Ação Primária:** Encerrei (ação `Terminate`) as instâncias EC2 designadas como `webserver` e `instancia-cli`.
- **Ação Secundária:** Excluí permanentemente os dois Security Groups gerados *(só liberados quando as máquinas virtuais atreladas evaporaram totalmente)*.

---

## 📸 Evidências de Execução

### 1. Validação: Página web exibindo "Olá do seu servidor web!" carregando no IPv4

<img src="./assets/01-browser-validation.webp" alt="Validação: Página web exibindo Olá do seu servidor web! carregando no IPv4" width="100%">

### 2. Ambas instâncias alvo (providas via Console e CloudShell) ativas

<img src="./assets/02-instances-running-useu2.webp" alt="Ambas instâncias alvo (providas via Console e CloudShell) ativas" width="100%">

### 3. Detalhamento das instâncias em status "Running"

<img src="./assets/03-instances-running.webp" alt="Detalhamento das instâncias em status Running" width="100%">

### 4. Processo de encerramento das instâncias exibindo o ciclo final

<img src="./assets/04-instances-terminated.webp" alt="Processo de encerramento das instâncias exibindo o ciclo final" width="100%">

### 5. Ambiente CloudShell emulando os comandos AWS CLI para subida de rede

<img src="./assets/05-cloudshell-cli.webp" alt="Ambiente CloudShell emulando os comandos AWS CLI para subida de rede" width="100%">

### 6. Retorno em formato JSON confirmando a criação pela API

<img src="./assets/06-cloudshell-cli-alternate.webp" alt="Retorno em formato JSON confirmando a criação pela API" width="100%">

### 7. Painel confirmando que ambos sistemas coexistem na mesma infraestrutura

<img src="./assets/07-instances-overview.webp" alt="Painel confirmando que ambos sistemas coexistem na mesma infraestrutura" width="100%">

> [!IMPORTANT]
> Alguns identificadores foram mascarados por boas práticas de segurança.

---

## 💡 Principais Aprendizados

- **Flexibilidade do Provisionamento:** Demonstrei que a AWS suporta tanto cliques humanos guiados, quanto infraestrutura invocável por terminal na prática (`Infrastructure as Scripts`).
- **Poder do User Data:** Reduz a engenharia manual pós-deploy. Posso simplesmente instanciar sistemas isolados nativamente operacionais evadindo completamente de conexões custosas como SSH apenas para lidar com pacotes base.
- **Segregação de Rede Eficiente:** Ter um IPv4 liberado não expõe os dados ao público nativamente. Sem inserir as aberturas correspondentes como a porta HTTP explícita nos arquivos de grupo na barreira, a conexão imediatamente quebra originando `Timeouts`.
- **Tratamento de Strings em Automações:** A API da AWS CLI demanda *User Data* formatado em `Base64`, evitando conflitos letais decorrentes de caracteres de escape complexos ou quebras de sintaxe nos JSON originais da CLI.

---

## 💰 Consciência de Custos & Limpeza

| Recurso | Free Tier? | Custo Estimado |
|---------|-----------|----------------|
| EC2 (t2.micro) × 2 | ✅ 750h/mês (12 meses) | $0,00 |
| CloudShell | ✅ Gratuito | $0,00 |
| **Total** | | **$0,00** |

> ⚠️ Lembre-se de limpar os recursos após o lab para evitar cobranças.

**Checklist de limpeza (Teardown):**

1. Encerrar (**Terminate**) ambas as instâncias EC2 criadas (via Console e via CloudShell).
2. Excluir os **Security Groups** e o **Key Pair** criados no lab.

---

## 🔗 Referências

- [AWS CloudShell User Guide](https://docs.aws.amazon.com/cloudshell/latest/userguide/welcome.html)
- [Query for the Latest Amazon Linux AMI IDs Using SSM](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/finding-an-ami.html#finding-an-ami-aws-cli)
- [AWS CLI `ec2 run-instances` Reference](https://docs.aws.amazon.com/cli/latest/reference/ec2/run-instances.html)
- [Artigo no Blog: Passo a Passo Técnico](https://labs.caiocesar.tec.br/post/explorando-a-aws-com-o-amazon-ec2-or-laboratorio-aws)

---

## 🏷️ Competências Demonstradas

`EC2` `CloudShell` `AWS CLI` `Security Groups` `User Data` `Key Pairs` `Base64 Encoding` `Bash Scripting` `🟢 Fundamental`

---

[← Voltar ao índice](../../../README.md)
