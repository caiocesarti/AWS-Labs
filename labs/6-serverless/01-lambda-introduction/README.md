<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 01 — Introdução ao AWS Lambda: Processamento de Imagens Serverless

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

## 📐 Arquitetura do Projeto

<div align="center">
  <img src="./assets/architecture-lambda-introduction.drawio.png" alt="Arquitetura do Projeto" width="700">
</div>

---

## ⚙️ Fases da Implementação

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

### 1. Preparação (S3): Criação dos buckets originais e destino
<img src="./assets/S3-buckets.png" width="100%">

### 2. Criação da Função: Inicialização da Lambda `CreateThumbnail`
<img src="./assets/Create-Thumbnail-Functions-Lambda.png" width="100%">

### 3. Criação Bem-sucedida: Confirmação de criação da Lambda e visibilidade de painel
<img src="./assets/Create-Thumbnail-Functions-Lambda-sucess.png" width="100%">

### 4. Edição Básica: Configuração de tempo limite e tamanho de memória
<img src="./assets/Edit-basic-settings-Create-Thumbnail-Functions-Lambda.png" width="100%">

### 5. Runtime e Role: Definição de permissões de execução compatíveis com S3
<img src="./assets/Edit-runtime-settings-Create-Thumbnail-Functions-Lambda.png" width="100%">

### 6. Deploy do Pacote: Upload do código .zip hospedado pelo S3 com dependências (Pillow)
<img src="./assets/Functions-Lambda-Upload-from-s3.png" width="100%">

### 7. Configuração de Gatilho: Evento associado a PUT de imagens no bucket fonte
<img src="./assets/Add-triggers-Lambda.png" width="100%">

### 8. Disparo de Teste: Payload do Evento JSON simulando um PUT no S3
<img src="./assets/Test-Thumbnail-Functions-Lambda.png" width="100%">

### 9. Monitoramento de Invocação: Gráficos em tempo real das invocações e erros da Lambda
<img src="./assets/Monitor-Thumbnail-Functions-Lambda.png" width="100%">

### 10. Sucesso/Output: Miniatura gerada com sucesso e arquivada via código
<img src="./assets/images-28032026-resized-S3-bucket-S3.png" width="100%">

### 11. Comparação Visual: Imagem Original vs. Miniatura Gerada (Thumbnail)

**Imagem Original:**
<img src="./assets/HappyFace.jpg" width="100%">

**Upload Processado (Miniatura):**
<img src="./assets/HappyFace%20(1).jpg" width="100%">

---

### 12. Rastreabilidade de Logs: Histórico de instâncias acionadas pela Lambda
<img src="./assets/CloudWatch-log.png" width="100%">

### 13. Análise de Performance: Confirmação de tempo de execução e memória faturável
<img src="./assets/CloudWatch-log-events.png" width="100%">

## 💡 Principais Aprendizados

- **Event-Driven vs Polling:** Em vez de ter um servidor procurando por arquivos novos (polling), a arquitetura Event-Driven reage apenas quando o evento ocorre. Isso elimina o desperdício de recursos e custos com servidores ociosos.
- **O uso do /tmp/:** Aprendi que a Lambda oferece um sistema de arquivos temporário. É essencial baixar a imagem para este diretório, processá-la e depois enviá-la ao destino, já que não podemos manipular a imagem "no ar" diretamente na memória em alguns casos de processamento de arquivos.
- **Estrutura de Eventos JSON:** A Lambda recebe as coordenadas do arquivo (bucket e chave), e não o arquivo em si. Entender como navegar no objeto JSON enviado pelo S3 é fundamental para o sucesso da função.

---

## 💰 Consciência de Custos

| Recurso | Free Tier? | Custo Estimado |
|---------|-----------|----------------|
| AWS Lambda | ✅ 1 Milhão de solicitações gratuitas/mês | $0,00 |
| Amazon S3 | ✅ Até 5GB no padrão Standard | $0,00 |
| **Total Estimado** | | **$0,00** |

---

## 🏷️ Competências Demonstradas

`AWS Lambda` `Amazon S3` `Event-Driven Automation` `Serverless Computing` `Python Boto3` `CloudWatch` `🔴 Avançado`

---

[← Voltar ao índice](../../../README.md)
