#!/usr/bin/env bash
# =============================================================================
# Lab 02 — Launch Amazon EC2 Instance via AWS CloudShell / AWS CLI
# =============================================================================
# Prerequisites:
#   - Run in AWS CloudShell (inherits IAM permissions from your active session).
#   - Create the EC2 Key Pair beforehand or pass an existing KEY_PAIR_NAME.
#   - Replace <your-name> with lowercase alphanumeric characters (no spaces).
# =============================================================================
set -euo pipefail

# -----------------------------------------------------------------------------
# STEP 1 — Configure resource identifiers (override via env vars if preferred)
# -----------------------------------------------------------------------------
LAB_OWNER="${LAB_OWNER:-<your-name>}"
SECURITY_GROUP_NAME="${LAB_OWNER}-web-sg"
INSTANCE_NAME="web-instance-${LAB_OWNER}"
KEY_PAIR_NAME="${KEY_PAIR_NAME:-keypair-${LAB_OWNER}}"
INSTANCE_TYPE="${INSTANCE_TYPE:-t3.micro}"
ALLOWED_HTTP_CIDR="${ALLOWED_HTTP_CIDR:-0.0.0.0/0}"

if [[ "${LAB_OWNER}" == "<your-name>" ]]; then
  echo "ERROR: Set LAB_OWNER before running (e.g., LAB_OWNER=caiocesar ./cloudshell-commands.sh)." >&2
  exit 1
fi

# -----------------------------------------------------------------------------
# STEP 2 — Create Security Group (HTTP port 80)
# Note: In production, place EC2 in private subnets behind an ALB/CloudFront
# with HTTPS (443) and restrict ingress to the ALB Security Group.
# -----------------------------------------------------------------------------
SECURITY_GROUP_ID="$(aws ec2 create-security-group \
  --group-name "${SECURITY_GROUP_NAME}" \
  --description "Allow HTTP traffic for EC2 lab" \
  --query "GroupId" \
  --output text)"

echo "Security Group created: ${SECURITY_GROUP_ID}"

aws ec2 authorize-security-group-ingress \
  --group-id "${SECURITY_GROUP_ID}" \
  --protocol tcp \
  --port 80 \
  --cidr "${ALLOWED_HTTP_CIDR}"

# -----------------------------------------------------------------------------
# STEP 3 — Resolve latest Amazon Linux 2023 AMI via SSM Parameter Store
# -----------------------------------------------------------------------------
AMI_ID="$(aws ssm get-parameter \
  --name "/aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64" \
  --query "Parameter.Value" \
  --output text)"

echo "Resolved AL2023 AMI: ${AMI_ID}"

# -----------------------------------------------------------------------------
# STEP 4 — Build User Data script and launch EC2 with IMDSv2 enforced
# -----------------------------------------------------------------------------
USER_DATA_SCRIPT="$(cat <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
dnf -y install httpd
systemctl enable --now httpd
echo '<!DOCTYPE html><html><body><h1>Hello from your EC2 Web Server!</h1></body></html>' > /var/www/html/index.html
EOF
)"

INSTANCE_ID="$(aws ec2 run-instances \
  --instance-type "${INSTANCE_TYPE}" \
  --image-id "${AMI_ID}" \
  --security-group-ids "${SECURITY_GROUP_ID}" \
  --key-name "${KEY_PAIR_NAME}" \
  --metadata-options "HttpTokens=required,HttpEndpoint=enabled,HttpPutResponseHopLimit=1" \
  --block-device-mappings '[{"DeviceName":"/dev/xvda","Ebs":{"Encrypted":true,"VolumeType":"gp3","DeleteOnTermination":true}}]' \
  --tag-specifications "ResourceType=instance,Tags=[{Key=Name,Value=${INSTANCE_NAME}},{Key=Environment,Value=lab}]" \
  --user-data "${USER_DATA_SCRIPT}" \
  --query "Instances[0].InstanceId" \
  --output text)"

echo "Instance '${INSTANCE_NAME}' launched successfully: ${INSTANCE_ID}"
echo "Wait ~2 minutes and inspect the public IPv4 in the EC2 Console."
