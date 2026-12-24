<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 01 — Introdução ao AWS Lambda: Processamento de Imagens Serverless

![Domain](https://img.shields.io/badge/Domain-Serverless-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Avan%C3%A7ado-EF4444?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%2B%20Code-232F3E?style=flat-square)

## 🚀 Resumo

Processamento de Dados Orientado a Eventos: Neste laboratório, explorei as capacidades computacionais *Serverless* da AWS com o **AWS Lambda**. Projetei uma arquitetura autônoma onde o upload de uma imagem em um bucket do **Amazon S3** dispara automaticamente uma função em **Python 3.12**. Utilizando a biblioteca **Pillow**, a função redimensiona a imagem para criar uma miniatura (thumbnail) e a armazena em um segundo bucket de destino, sem a necessidade de gerenciar qualquer servidor.

---

## 💼 Caso de Uso Real

- **Indústria:** E-commerce e Portais de Conteúdo
- **Problema:** Em um site de vendas, os usuários faziam upload de fotos de produtos que chegavam a 10 MB. O site precisava exibir miniaturas rápidas para o catálogo, mas o servidor principal da aplicação ficava lento ao processar essas imagens de forma síncrona, afetando a experiência de navegação de todos os clientes.
- **Solução:** Desacoplei o processamento de imagens utilizando **AWS Lambda**. Integrei o bucket S3 de origem para atuar como gatilho. Agora, assim que a foto é salva, a Lambda acorda, gera a miniatura em milissegundos e a salva em um bucket de saída. O servidor principal da aplicação ficou livre para focar apenas nas vendas, enquanto a escalabilidade do processamento de imagens tornou-se infinita e extremamente barata, já que pago apenas pelo tempo exato de execução de cada redimensionamento.

---

## 🎯 Objetivos de Aprendizado

- Criar funções **AWS Lambda** utilizando o runtime Python 3.12.
- Configurar gatilhos (Triggers) automáticos baseados em eventos do **Amazon S3**.
- Manipular arquivos em tempo real utilizando a biblioteca **Pillow** dentro do ambiente Serverless.
- Gerenciar permissões de acesso granulares via **IAM Roles** (Leitura no S3 de origem e Escrita no S3 de destino).
- Utilizar o armazenamento efêmero `/tmp/` da Lambda para processamento temporário de arquivos.
- Monitorar execuções e depurar erros através do **Amazon CloudWatch Logs**.

---

## 🛠️ Serviços AWS Utilizados

| Serviço | Papel no Lab |
|---------|-------------|
| **AWS Lambda** | Execução do código Python para redimensionamento de imagens. |
| **Amazon S3** | Armazenamento dos buckets de origem (fotos brutas) e destino (miniaturas). |
| **Amazon CloudWatch** | Monitoramento de métricas e retenção de logs de execução. |
| **AWS IAM** | Definição da role de execução com permissões de privilégio mínimo. |

---

## 🏗️ Arquitetura da Solução

<div align="center">
  <img src="./assets/architecture-lambda-introduction.drawio.webp" alt="Arquitetura do Projeto" width="700">
</div>

---

## 🔒 Segurança & Well-Architected

- **Controles aplicados no lab:**
  - Separação obrigatória entre bucket de origem (`<bucket>`) e destino (`<bucket>-resized`) prevenindo loops recursivos infinitos de invocação Lambda.
  - Código [src/index.py](./src/index.py) sanitiza keys S3 (`unquote_plus` + `Path(key).name`, mitigando *path traversal*) e utiliza `tempfile.TemporaryDirectory()` garantindo limpeza imediata do `/tmp` entre invocações *warm*.
- **Endurecimento para produção (Production Hardening):**
  - Configurar **Reserved Concurrency**, **SQS Dead-Letter Queue (DLQ)** / **Lambda Destinations** para falhas de processamento e validação de tipo/tamanho de imagem (prevenindo *decompression bombs* no Pillow).
  - Restringir a Role IAM a `s3:GetObject` somente no bucket de entrada e `s3:PutObject` somente no bucket de saída.

---

## 🖥️ Etapas do Laboratório

### Parte 1 — Preparação do Storage (S3)

- **Ação:** Criei dois buckets: `images-original-66f` e `images-resized-66f`.
- **Propósito:** Isolar o ambiente de entrada do ambiente de saída, evitando loops infinitos onde a Lambda redimensionaria a própria miniatura.

### Parte 2 — Desenvolvimento da Função (Lambda)

- **Ação:** Criei a função `CreateThumbnail` e configurei a Role do IAM.
- **Implementação:** Desenvolvi o script em Python utilizando o SDK `boto3`. Como a biblioteca `Pillow` não é nativa do Lambda, preparei um pacote de implantação (.zip) contendo as dependências necessárias para o processamento de imagem.

### Parte 3 — Configuração do Gatilho

- **Ação:** Adicionei um gatilho de "S3 Event Notification" na Lambda.
- **Filtro:** Configurei para disparar apenas em eventos de `s3:ObjectCreated:*` e opcionalmente para extensões específicas, garantindo que a função não seja invocada por arquivos desnecessários.

### Parte 4 — Testes e Validação

- **Ação:** Realizei o upload de uma imagem de alta resolução e monitorei o CloudWatch Logs.
- **Resultado:** Validei que o bucket de destino recebeu a versão reduzida da imagem instantaneamente, com o log confirmando o sucesso do processamento.

---

## 📸 Evidências de Execução

<details>
<summary><b>📸 Expandir todas as 14 evidências de execução</b></summary>

### 1. Preparação (S3): Criação dos buckets originais e destino

<img src="./assets/S3-buckets.webp" alt="Preparação (S3): Criação dos buckets originais e destino" width="100%">

### 2. Criação da Função: Inicialização da Lambda `CreateThumbnail`

<img src="./assets/Create-Thumbnail-Functions-Lambda.webp" alt="Criação da Função: Inicialização da Lambda CreateThumbnail" width="100%">

### 3. Criação Bem-sucedida: Confirmação de criação da Lambda e visibilidade de painel

<img src="./assets/Create-Thumbnail-Functions-Lambda-sucess.webp" alt="Criação Bem-sucedida: Confirmação de criação da Lambda e visibilidade de painel" width="100%">

### 4. Edição Básica: Configuração de tempo limite e tamanho de memória

<img src="./assets/Edit-basic-settings-Create-Thumbnail-Functions-Lambda.webp" alt="Edição Básica: Configuração de tempo limite e tamanho de memória" width="100%">

### 5. Runtime e Role: Definição de permissões de execução compatíveis com S3

<img src="./assets/Edit-runtime-settings-Create-Thumbnail-Functions-Lambda.webp" alt="Runtime e Role: Definição de permissões de execução compatíveis com S3" width="100%">

### 6. Deploy do Pacote: Upload do código .zip hospedado pelo S3 com dependências (Pillow)

<img src="./assets/Functions-Lambda-Upload-from-s3.webp" alt="Deploy do Pacote: Upload do código .zip hospedado pelo S3 com dependências (Pillow)" width="100%">

### 7. Configuração de Gatilho: Evento associado a PUT de imagens no bucket fonte

<img src="./assets/Add-triggers-Lambda.webp" alt="Configuração de Gatilho: Evento associado a PUT de imagens no bucket fonte" width="100%">

### 8. Disparo de Teste: Payload do Evento JSON simulando um PUT no S3

<img src="./assets/Test-Thumbnail-Functions-Lambda.webp" alt="Disparo de Teste: Payload do Evento JSON simulando um PUT no S3" width="100%">

### 9. Monitoramento de Invocação: Gráficos em tempo real das invocações e erros da Lambda

<img src="./assets/Monitor-Thumbnail-Functions-Lambda.webp" alt="Monitoramento de Invocação: Gráficos em tempo real das invocações e erros da Lambda" width="100%">

### 10. Sucesso/Output: Miniatura gerada com sucesso e arquivada via código

<img src="./assets/images-28032026-resized-S3-bucket-S3.webp" alt="Sucesso/Output: Miniatura gerada com sucesso e arquivada via código" width="100%">

### 11. Comparação Visual: Imagem Original vs. Miniatura Gerada (Thumbnail)

**Imagem Original:**
<img src="./assets/HappyFace.webp" alt="Comparação Visual: Imagem Original vs. Miniatura Gerada (Thumbnail)" width="100%">

**Upload Processado (Miniatura):**
<img src="./assets/happyface-sample.webp" alt="Miniatura gerada (Thumbnail) pela função AWS Lambda" width="100%">

---

### 12. Rastreabilidade de Logs: Histórico de instâncias acionadas pela Lambda

<img src="./assets/CloudWatch-log.webp" alt="Rastreabilidade de Logs: Histórico de instâncias acionadas pela Lambda" width="100%">

### 13. Análise de Performance: Confirmação de tempo de execução e memória faturável

<img src="./assets/CloudWatch-log-events.webp" alt="Análise de Performance: Confirmação de tempo de execução e memória faturável" width="100%">

</details>

---

## 💡 Principais Aprendizados

- **Event-Driven vs Polling:** Em vez de ter um servidor procurando por arquivos novos (polling), a arquitetura Event-Driven reage apenas quando o evento ocorre. Isso elimina o desperdício de recursos e custos com servidores ociosos.
- **O uso do /tmp/:** Aprendi que a Lambda oferece um sistema de arquivos temporário. É essencial baixar a imagem para este diretório, processá-la e depois enviá-la ao destino, já que não podemos manipular a imagem "no ar" diretamente na memória em alguns casos de processamento de arquivos.
- **Estrutura de Eventos JSON:** A Lambda recebe as coordenadas do arquivo (bucket e chave), e não o arquivo em si. Entender como navegar no objeto JSON enviado pelo S3 é fundamental para o sucesso da função.

---

## 💰 Consciência de Custos & Limpeza

| Recurso | Free Tier? | Custo Estimado |
|---------|-----------|----------------|
| AWS Lambda | ✅ 1 Milhão de solicitações gratuitas/mês | $0,00 |
| Amazon S3 | ✅ Até 5GB no padrão Standard | $0,00 |
| **Total Estimado** | | **$0,00** |

**Checklist de limpeza (Teardown):**

1. Remover o gatilho S3 e excluir a função **AWS Lambda**, sua Role IAM e o **CloudWatch Log Group**.
2. Esvaziar e excluir ambos os buckets **S3** (origem e `-resized`).

---

## 🔗 Referências

- [Tutorial: Using an Amazon S3 Trigger to Create Thumbnail Images](https://docs.aws.amazon.com/lambda/latest/dg/with-s3-tutorial.html)
- [Preventing Recursive Loops in AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/invocation-recursion.html)
- [AWS Lambda Security Overview](https://docs.aws.amazon.com/lambda/latest/dg/lambda-security.html)
- [Artigo no Blog: Passo a Passo Técnico](https://labs.caiocesar.tec.br/post/processamento-de-imagens-serverless)

---

## 🏷️ Competências Demonstradas

`AWS Lambda` `Amazon S3` `Event-Driven Automation` `Serverless Computing` `Python Boto3` `CloudWatch` `🔴 Avançado`

---

[← Voltar ao índice](../../../README.md)
