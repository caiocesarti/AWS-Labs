<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 06 — AWS SSM Parameter Store e KMS: Gestão Segura de Segredos

![Domain](https://img.shields.io/badge/Domain-Security%20%26%20Compliance-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Intermedi%C3%A1rio-F59E0B?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%2B%20IaC-232F3E?style=flat-square)

## 🚀 Resumo

Gestão e Blindagem de Segredos Sensíveis: Neste laboratório, isolei configurações críticas de aplicação utilizando o **AWS SSM Parameter Store** em conjunto com o **AWS Key Management Service (KMS)**. Centralizei a gestão de variáveis simples (como URLs) e estabeleci parâmetros criptografados do tipo `SecureString` para dados sensíveis (como senhas), garantindo que nenhum segredo fique exposto no código-fonte das aplicações.

---

## 💼 Caso de Uso Real

- **Indústria:** Desenvolvimento de Software e Engenharia de Dados
- **Problema:** Em um projeto anterior, desenvolvedores deixaram as credenciais de acesso ao Banco de Dados fixas no código (Hardcoded). Durante um push para o GitHub, essas chaves foram vazadas para um repositório público, resultando em um incidente de segurança onde o banco de dados foi invadido.
- **Solução:** Removi todas as senhas do código. Agora, utilizo o **SSM Parameter Store** como um cofre central. A senha do banco é armazenada como uma `SecureString`, protegida pela criptografia AES-256 do **AWS KMS**. Quando a aplicação sobe (seja no EC2 ou Lambda), ela faz uma chamada à API do SSM para resgatar o segredo. Se o código for vazado no GitHub, o invasor verá apenas um caminho (ex: `/app/prod/db_password`), mas não terá acesso ao valor real, que fica protegido pela camada de identidade da AWS.

---

## 🎯 Objetivos de Aprendizado

- Criar hierarquias organizadas de parâmetros (ex: `/app/dev` vs `/app/prod`).
- Armazenar variáveis sensíveis utilizando o tipo **SecureString** com criptografia KMS.
- Diferenciar o uso de Strings simples (não taxadas) de SecureStrings (seguras).
- Gerenciar versões de parâmetros e utilizar Labels para controle de mudanças.
- Administrar **Key Policies** no KMS para controlar quem pode descriptografar os dados.
- Validar o resgate de segredos via **AWS CLI (CloudShell)** testando as flags de descriptografia.

---

## 🛠️ Serviços AWS Utilizados

| Serviço | Papel no Lab |
|---------|-------------|
| **AWS SSM Parameter Store** | Repositório central de configurações e segredos. |
| **AWS KMS** | Motor de criptografia responsável por proteger as SecureStrings. |
| **AWS CloudShell** | Interface de linha de comando usada para validar o acesso aos parâmetros. |

---

## 🏗️ Arquitetura da Solução

<div align="center">
  <img src="./assets/architecture-ssm-parameter-store.drawio.webp" alt="Arquitetura da Solução" width="700">
</div>

---

## 🔒 Segurança & Well-Architected

- **Controles aplicados no lab:**
  - Segredos armazenados exclusivamente como **`SecureString`** criptografados com **AWS KMS** (nunca em texto plano no código ou variáveis estáticas).
  - Leitura programática sob demanda via IAM Role com auditoria nativa no CloudTrail (`GetParameter` + `kms:Decrypt`).
- **Endurecimento para produção (Production Hardening):**
  - Utilizar **KMS CMK** com rotação automática anual e política IAM restrita ao prefixo hierárquico (`/app/prod/*`) com condição `kms:ViaService` — ver [iac/kms-ssm-secrets](../../../iac/kms-ssm-secrets/).
  - Para segredos que exigem **rotação automática gerenciada** (ex.: credenciais RDS), utilizar **AWS Secrets Manager**.

---

## 🖥️ Etapas do Laboratório

### 1. ⚙️ Configurações de Ambiente (Strings Simples)

- **Ação:** Criei parâmetros para endereços de banco de dados em ambientes diferentes: `/minha-app/dev/db_url` e `/minha-app/prod/db_url`.
- **Resultado:** Estes dados são strings abertas no console, ideais para URLs e metadados que não são sigilosos, mas precisam de centralização.

### 2. 🛡️ O Cofre de Senhas (KMS + SecureString)

- **Ação:** Armazenei a senha real no parâmetro `/minha-app/prod/db_password`.
- **Implementação:** Selecionei o tipo `SecureString` e a chave KMS padrão (`aws/ssm`). O valor da senha tornou-se visualmente ilegível no console da AWS, aparecendo apenas como asteriscos ou chaves encriptadas.

### 3. 🔍 Validação via CLI (AWS CloudShell)

- **Ação:** Executei comandos no terminal para simular o comportamento de uma aplicação.
- **Teste 1:** Tentei ler o parâmetro sem a flag de descriptografia. O resultado foi um hash encriptado, provando que o dado está protegido em repouso.
- **Teste 2:** Usei o comando `aws ssm get-parameter --name ... --with-decryption`. Como meu usuário tem permissão no KMS, o sistema revelou a senha em texto claro, validando o fluxo de integração seguro.

---

## 📸 Evidências de Execução

<details>
<summary><b>📸 Expandir todas as 11 evidências de execução</b></summary>

### 1. Configuração de Parâmetros: Definição de variáveis de ambiente para Dev e Prod

<img src="./assets/01-create-parameter-dev.webp" alt="Configuração de Parâmetros: Definição de variáveis de ambiente para Dev e Prod" width="100%">
<img src="./assets/02-create-parameter-prod.webp" alt="Configuração de Parâmetros: Definição de variáveis de ambiente para Dev e Prod" width="100%">
<img src="./assets/09-my-parameters.webp" alt="Configuração de Parâmetros: Definição de variáveis de ambiente para Dev e Prod" width="100%">

---

### 2. Segurança e Organização: Configuração de KMS e Labels para os parâmetros

<img src="./assets/03-configure-key.webp" alt="Segurança e Organização: Configuração de KMS e Labels para os parâmetros" width="100%">
<img src="./assets/04-add-labels.webp" alt="Segurança e Organização: Configuração de KMS e Labels para os parâmetros" width="100%">
<img src="./assets/05-key-policy.webp" alt="Segurança e Organização: Configuração de KMS e Labels para os parâmetros" width="100%">
<img src="./assets/06-key-summary.webp" alt="Segurança e Organização: Configuração de KMS e Labels para os parâmetros" width="100%">

---

### 3. Gerenciamento de Segredos: Armazenamento de senhas como SecureString

<img src="./assets/07-create-parameter-password-dev.webp" alt="Gerenciamento de Segredos: Armazenamento de senhas como SecureString" width="100%">
<img src="./assets/08-create-parameter-password-prod.webp" alt="Gerenciamento de Segredos: Armazenamento de senhas como SecureString" width="100%">

---

### 4. Validação via CLI: Teste de resgate de parâmetros no AWS CloudShell

<img src="./assets/10-cloudshell-without-decryption.webp" alt="Validação via CLI: Teste de resgate de parâmetros no AWS CloudShell" width="100%">
<img src="./assets/11-cloudshell-with-decryption.webp" alt="Validação via CLI: Teste de resgate de parâmetros no AWS CloudShell" width="100%">

</details>

---

## 💡 Principais Aprendizados

- **Custo-Benefício:** O SSM Parameter Store (nível Standard) é gratuito para até 10.000 variáveis. É uma alternativa extremamente econômica ao AWS Secrets Manager para casos onde não preciso de rotação automática de senhas.
- **Segurança em Camadas:** Aprendi que, mesmo se alguém tiver acesso ao console do SSM, se não tiver permissão na "Key Policy" do KMS, não conseguirá ver o valor real da senha. Isso cria uma barreira dupla de proteção.
- **Adeus ao Hardcoded:** Centralizar configurações permite que eu altere uma senha ou URL em um único lugar e todas as minhas instâncias EC2 ou funções Lambda recebam a atualização na próxima execução, sem precisar redeployar código.

---

## 💰 Consciência de Custos & Limpeza

| Recurso | Free Tier? | Custo Estimado |
|---------|-----------|----------------|
| SSM Parameter Store | ✅ Grátis para parâmetros Standard | $0,00 |
| AWS KMS | ✅ Chaves gerenciadas pela AWS para SSM são gratuitas | $0,00 |

**Checklist de limpeza (Teardown):**

1. Excluir os parâmetros de teste no **AWS Systems Manager → Parameter Store**.
2. Agendar exclusão de eventual **KMS CMK** criada exclusivamente para o lab (mínimo 7 dias; chave gerenciada `aws/ssm` não tem custo).

---

## 🔗 Referências

- [AWS Systems Manager Parameter Store](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-parameter-store.html)
- [Working with `SecureString` Parameters](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-paramstore-about.html#sysman-paramstore-securestring)
- [Módulo Terraform de Referência: `iac/kms-ssm-secrets`](../../../iac/kms-ssm-secrets/)
- [Artigo no Blog: Passo a Passo Técnico](https://labs.caiocesar.tec.br/post/aws-ssm-parameter-store-e-kms-gestao-segura-de-segredos-or-laboratorio-aws)

---

## 🏷️ Competências Demonstradas

`AWS SSM Parameter Store` `KMS` `SecureString` `Gestão de Segredos` `Segurança de Aplicação` `AWS CLI` `🟡 Intermediário`

---

[← Voltar ao índice](../../../README.md)
