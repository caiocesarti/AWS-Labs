#!/usr/bin/env bash
# =============================================================================
# Lab 04 — Format, Mount, and Persist an Additional Amazon EBS Volume (ext4)
# =============================================================================
set -euo pipefail

DEVICE="${1:-/dev/xvdf}"
MOUNT_DIR="${2:-/mnt/dados}"

echo "Listing attached block devices..."
lsblk

if [[ ! -b "${DEVICE}" ]]; then
  echo "ERROR: Block device '${DEVICE}' not found. Check 'lsblk' (NVMe instances use /dev/nvme1n1)." >&2
  exit 1
fi

# Safety check: never format a device that already has a filesystem
FS_INFO="$(sudo file -s "${DEVICE}")"
if [[ "${FS_INFO}" == *": data" ]]; then
  echo "No filesystem detected on ${DEVICE}. Formatting as ext4..."
  sudo mkfs -t ext4 "${DEVICE}"
else
  echo "Existing filesystem detected on ${DEVICE} (${FS_INFO}). Skipping mkfs to protect data."
fi

echo "Creating mount point ${MOUNT_DIR}..."
sudo mkdir -p "${MOUNT_DIR}"

echo "Mounting ${DEVICE} to ${MOUNT_DIR}..."
sudo mount "${DEVICE}" "${MOUNT_DIR}"

# Persist mount across reboots using filesystem UUID (recommended on AWS Nitro/NVMe)
UUID="$(sudo blkid -s UUID -o value "${DEVICE}")"
if [[ -n "${UUID}" ]] && ! grep -q "UUID=${UUID}" /etc/fstab; then
  echo "Adding persistent UUID entry to /etc/fstab..."
  echo "UUID=${UUID}  ${MOUNT_DIR}  ext4  defaults,nofail  0  2" | sudo tee -a /etc/fstab >/dev/null
  sudo mount -a
fi

echo "Validation:"
lsblk
df -hT "${MOUNT_DIR}"
echo "SUCCESS: ${MOUNT_DIR} is mounted and persisted via /etc/fstab."
