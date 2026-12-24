#!/usr/bin/env bash
set -euo pipefail

dnf -y update
dnf -y install httpd
systemctl enable --now httpd

# Fetch instance metadata securely using IMDSv2
IMDS_TOKEN="$(curl -fsS -X PUT "http://169.254.169.254/latest/api/token" \
  -H "X-aws-ec2-metadata-token-ttl-seconds: 21600")"
INSTANCE_ID="$(curl -fsS -H "X-aws-ec2-metadata-token: ${IMDS_TOKEN}" \
  "http://169.254.169.254/latest/meta-data/instance-id")"
AZ="$(curl -fsS -H "X-aws-ec2-metadata-token: ${IMDS_TOKEN}" \
  "http://169.254.169.254/latest/meta-data/placement/availability-zone")"

cat <<EOF > /var/www/html/index.html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Auto Scaling + ALB Demo</title>
</head>
<body>
  <h1>EC2 Auto Scaling Web Server</h1>
  <p><strong>Instance ID:</strong> ${INSTANCE_ID}</p>
  <p><strong>Availability Zone:</strong> ${AZ}</p>
  <p><strong>Hostname:</strong> $(hostname -f)</p>
</body>
</html>
EOF
