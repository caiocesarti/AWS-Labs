<div align="right">
  <a href="./README-en.md">🇺🇸 English</a> |
  <a href="./README.md">🇧🇷 Português</a>
</div>

# Lab 04 — Amazon EBS: Provisionamento, Montagem Linux e Políticas de Auto-Snapshot

![Domain](https://img.shields.io/badge/Domain-Storage-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Level](https://img.shields.io/badge/Level-Intermedi%C3%A1rio-F59E0B?style=flat-square)
![Type](https://img.shields.io/badge/Type-Hands--On%20%2B%20Script-232F3E?style=flat-square)

## 🚀 Resumo

Provisionamento de armazenamento em bloco persistente com **Amazon EBS (SSD `gp3`)** desacoplado do ciclo de vida da instância **Amazon EC2**, formatação e montagem segura no Linux (`ext4` + persistência via UUID em `/etc/fstab`) e automação de backups incrementais diários com o **Amazon Data Lifecycle Manager (DLM)**.

---

## 💼 Caso de Uso Real

- **Indústria:** Bancos de Dados / Infraestrutura Core
- **Problema:** Um servidor Linux rodando banco de dados sofre uma falha de sistema operacional ou encerramento inesperado de instância. Se os dados residirem apenas no volume raiz com `DeleteOnTermination` ativado (ou em *Instance Store* efêmero), ocorre perda definitiva de dados.
- **Solução:** Adotar o padrão **Stateless Compute, Stateful Storage**: manter o sistema operacional no volume raiz e armazenar dados críticos em um volume **Amazon EBS (`gp3`)** dedicado montado em `/mnt/dados`. Em caso de falha da EC2, o volume é desanexado e acoplado a uma nova instância na mesma AZ, enquanto políticas do **DLM** garantem snapshots incrementais automáticos baseados em tags com retenção de 7 dias.

---

## 🎯 Objetivos de Aprendizado

- Separar o armazenamento de sistema operacional (volume raiz) de um volume de dados **Amazon EBS (`gp3`)** adicional.
- Identificar dispositivos de bloco no Linux (`lsblk`), verificar ausência de filesystem prévio (`file -s`), formatar em `ext4` (`mkfs`) e montar em `/mnt/dados`.
- Persistir a montagem após reinicializações utilizando o UUID do volume em `/etc/fstab` (evitando falhas de renomeação NVMe).
- Criar uma **EBS Snapshot Lifecycle Policy** no **Amazon Data Lifecycle Manager (DLM)** filtrada por tag (`Backup=True`) com retenção rotativa de 7 snapshots.

---

## 🛠️ Serviços AWS Utilizados

| Serviço | Papel no Lab |
| --- | --- |
| **Amazon EC2** | Instância Linux responsável por anexar e montar o volume de dados. |
| **Amazon EBS (`gp3`)** | Armazenamento em bloco SSD persistente com ciclo de vida independente da instância EC2. |
| **Amazon Data Lifecycle Manager (DLM)** | Automação de criação e retenção de snapshots incrementais do EBS com base em tags. |

---

## 🏗️ Arquitetura da Solução

```mermaid
graph TD
    EC2["Amazon EC2 (Linux)"] -->|Attach| EBS_ROOT[("EBS Root Volume (OS)")]
    EC2 -->|Mount /mnt/dados| EBS_DATA[("EBS Secondary Volume (gp3)")]
    DLM["Data Lifecycle Manager"] -.->|"Tag Filter: Backup=True"| EBS_DATA
    DLM -.->|"Daily Incremental Snapshot"| SNAP["EBS Snapshot (7-day retention)"]

    style EC2 fill:#ff9900,stroke:#232f3e,stroke-width:2px,color:#fff
    style EBS_DATA fill:#3b48cc,stroke:#232f3e,stroke-width:2px,color:#fff
    style DLM fill:#232f3e,stroke:#ff9900,stroke-width:2px,color:#fff
```

---

## 🔒 Segurança & Well-Architected

- **Controles aplicados no lab:**
  - Script [src/mount-ebs.sh](./src/mount-ebs.sh) valida o dispositivo com `file -s` antes de executar `mkfs -t ext4`, impedindo formatação acidental de volumes com dados existentes, e registra o UUID em `/etc/fstab` com opção `nofail`.
  - Seleção por tag (`Backup=True`) no DLM evita snapshots redundantes de volumes efêmeros e mantém previsibilidade de custos.
- **Endurecimento para produção (Production Hardening):**
  - Ativar **EBS Encryption by Default** na conta/região com **KMS CMK** (criptografando automaticamente volumes e snapshots derivados).
  - Substituir acesso SSH direto (porta 22) por **AWS Systems Manager (SSM) Session Manager** sem portas de entrada abertas.
  - Configurar cópia cross-region de snapshots no DLM (ou **AWS Backup** com Vault Lock) para requisitos de Disaster Recovery (RPO/RTO multi-região).

---

## 🖥️ Etapas do Laboratório

### 1. 📋 Provisionamento da EC2 e Volume EBS Secundário

- **Ação:** Lancei uma instância EC2 Linux com volume raiz padrão e anexei um volume secundário **EBS `gp3`** dedicado, etiquetado com `Backup=True`.

### 2. 💻 Formatação, Montagem e Persistência no Linux

- **Ação:** Conectado à instância, executei o fluxo documentado em [src/mount-ebs.sh](./src/mount-ebs.sh):
  - Identificação do dispositivo via `lsblk` (`/dev/xvdf` ou `/dev/nvme1n1` em instâncias Nitro).
  - Verificação de volume virgem (`sudo file -s /dev/xvdf`) seguida de formatação `ext4` (`sudo mkfs -t ext4 /dev/xvdf`).
  - Criação do ponto de montagem (`sudo mkdir -p /mnt/dados`), montagem (`sudo mount`) e registro persistente via `blkid` UUID em `/etc/fstab`.

### 3. ⏱️ Automação de Snapshots com Data Lifecycle Manager (DLM)

- **Ação:** Criei uma política no **Data Lifecycle Manager** selecionando volumes com a tag `Backup=True`, agenda diária e retenção rotativa de **7 snapshots** incrementais.

---

## 📸 Evidências de Execução

### 1. Volume EBS secundário anexado e em estado `in-use` na instância EC2

<img src="./assets/01-ebs-volume-attached.webp" alt="Console EC2 exibindo volume EBS secundário anexado em estado in-use" width="100%">

### 2. Verificação via `df -h` confirmando montagem do filesystem `ext4` em `/mnt/dados`

<img src="./assets/02-ebs-mounted-linux.webp" alt="Terminal Linux exibindo saída de df -h com volume EBS montado em /mnt/dados" width="100%">

### 3. Política de snapshots diários configurada no Amazon Data Lifecycle Manager (DLM)

<img src="./assets/03-ebs-snapshot-policy.webp" alt="Console do Amazon DLM exibindo política de snapshot automático configurada" width="100%">

> [!IMPORTANT]
> Identificadores de instância e volume foram mascarados por boas práticas de segurança. O script de automação completo está disponível em [src/mount-ebs.sh](./src/mount-ebs.sh).

---

## 💡 Principais Aprendizados

- **Desacoplamento de compute e storage:** Separar dados de aplicação do volume raiz permite substituir ou redimensionar instâncias EC2 preservando a integridade dos dados no volume EBS secundário.
- **Segurança operacional com `mkfs` e `/etc/fstab`:** Validar o volume com `lsblk` e `file -s` antes de formatar evita sobrescrita destrutiva; montar por **UUID** com `nofail` impede que a instância trave no boot caso o volume esteja desanexado.
- **Snapshots incrementais reduzem custos:** Os *EBS Snapshots* armazenam apenas os blocos alterados desde o último snapshot no Amazon S3, otimizando armazenamento sem comprometer restaurações completas.

---

## 💰 Consciência de Custos & Limpeza

| Recurso | Free Tier? | Custo Estimado |
| --- | --- | --- |
| EC2 (`t3.micro`) | ✅ 750h/mês (12 meses) | $0,00 |
| EBS (`gp3`, 8–10 GB) | ✅ 30 GB/mês | $0,00 |
| EBS Snapshots | ✅ 1 GB/mês gratuito | $0,00 |
| **Total Estimado** | | **$0,00** |

**Checklist de limpeza (Teardown):**

1. Excluir a política de ciclo de vida no **Data Lifecycle Manager (DLM)**.
2. Deletar os **EBS Snapshots** gerados.
3. Encerrar a instância **EC2** e excluir o volume **EBS secundário** (caso esteja configurado para persistir após o término).

---

## 🔗 Referências

- [Amazon EBS Volumes User Guide](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volumes.html)
- [Make an Amazon EBS Volume Available for Use on Linux](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-using-volumes.html)
- [Automate Backups with Amazon Data Lifecycle Manager](https://docs.aws.amazon.com/ebs/latest/userguide/snapshot-lifecycle.html)
- [Amazon EBS Encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html)

---

## 🏷️ Competências Demonstradas

`EBS` `Linux CLI` `ext4` `mount` `fstab` `Data Lifecycle Manager` `Snapshots` `Disaster Recovery` `🟡 Intermediário`

---

[← Voltar ao índice](../../../README.md)
