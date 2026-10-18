<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 02 — AWS Security Token Service (STS)

## 🚀 Resumo
Gestão de Identidade Dinâmica. Neste laboratório, demonstrei a implementação de credenciais temporárias utilizando o pacote **AWS STS (Security Token Service)** e **Boto3 (Python)**. Substituí o uso de chaves permanentes por um processo onde o código assume uma **IAM Role** de acesso restrito (`AssumeRole`), recebendo chaves válidas por apenas 1 hora para operações seguras no Amazon S3.

---

## 💼 Caso de Uso Real
- **Indústria:** Automação Cloud e Integração de Sistemas
- **Problema:** Um script de automação precisava ler dados de um bucket S3 diariamente. O administrador gerou um par de chaves fixas (Access Key / Secret Key), mas o desenvolvedor as deixou expostas em um repositório público do GitHub. Horas depois, as chaves foram usadas para vazar toda a base de dados da empresa.
- **Solução:** Reformulei a arquitetura para forçar o uso de Credenciais Temporárias. Criei um script Python que utiliza o `AssumeRole` do AWS STS. O usuário que executa o script não tem permissão de leitura no S3, apenas a permissão para assumir uma Role específica. O código solicita acesso ao STS, recebe chaves temporárias que autorizam a leitura no S3 por tempo limitado e executa a tarefa. Mesmo se essas chaves vazarem, elas expiram sozinhas em minutos, neutralizando ataques sem necessidade de intervenção humana.

---

## 🎯 Objetivos de Aprendizado

- Diferenciar na prática entre **IAM Policies** (o que pode ser feito) e **Trust Policies** (quem pode fazer).
- Provisionar **IAM Roles** parametrizadas para delegar permissões a scripts e aplicações.
- Utilizar a API `AssumeRole` via SDK Python (Boto3) para solicitar credenciais efêmeras.
- Capturar e gerenciar variáveis de segurança (Access Key, Secret Key e Session Token) no código.
- Validar o acesso temporário ao **Amazon S3** e confirmar o bloqueio automático após a expiração.

---

## 🛠️ Serviços AWS Utilizados

| Serviço       | Papel no Lab                                               |
| ------------- | ---------------------------------------------------------- |
| **AWS STS**   | Emissor (Token Provider) das chaves de curta duração.      |
| **AWS IAM**   | Criação da Role, do usuário e das políticas de confiança.  |
| **Amazon S3** | Recurso de destino para validar as permissões temporárias. |

---

## 🖥️ Etapas do Laboratório

### 1. ⚙️ Configuração de Usuário e Role (IAM)
- **Ação:** Criei o usuário "Operador" sem permissões diretas.
- **Configuração da Role:** Criei a `S3-Access-Role` com permissão de leitura no S3. Configurei a **Trust Policy** para permitir que apenas o ARN do "Operador" pudesse assumir essa Role.

### 2. 💻 Desenvolvimento do Script (AssumeRole)
- **Ação:** Desenvolvi uma aplicação em Python para gerenciar a solicitação de tokens.
- **Implementação:** O script usa `boto3.client('sts')` para executar a função `assume_role`. Extraí as strings `AccessKeyId`, `SecretAccessKey` e `SessionToken` do payload retornado.
- **Código-Fonte:** O script completo está disponível em [src/assume_role.py](./src/assume_role.py).

### 3. 🔍 Validação e Teste de Expiração
- **Ação:** Injetamos as credenciais temporárias em um novo cliente S3 no Boto3.
- **Resultado:** O script listou os arquivos do bucket com sucesso (HTTP 200). Validei que as permissões originais do usuário continuavam bloqueadas, provando que o acesso só foi possível através do STS.

---

## 📸 Evidências de Execução

### 1. Programmatic Access Setup: Criando credenciais para o usuário 'Operador' iniciar o processo de STS
<img src="./assets/01-create-access-key.png" width="100%">

## 💡 Principais Aprendizados

- **Segurança Transiente:** Tokens dinâmicos mitigam danos se o código ou a máquina local forem comprometidos. Esta é a base de funcionamento das Instance Profiles e Lambda Execution Roles.
- **Trust Policies:** Aprendi que uma Permission Policy diz "Bata no S3", mas a Trust Policy é quem decide "Quem pode bater no S3". Sem uma Trust Policy configurada corretamente, o STS revoga imediatamente qualquer tentativa de assumir a função.

---

## 💰 Consciência de Custos

| Recurso | Free Tier?                                    | Custo Estimado |
| ------- | --------------------------------------------- | -------------- |
| AWS STS | ✅ Operações de geração de token são gratuitas | $0,00          |
| AWS IAM | ✅ Gratuito                                    | $0,00          |

---

## 🏷️ Competências Demonstradas

`AWS STS` `AssumeRole` `Credenciais Temporárias` `Python Boto3` `Trust Policies` `Segurança Automatizada` `🟢 Fundamental`

---

[← Voltar ao índice](../../../README.md)
