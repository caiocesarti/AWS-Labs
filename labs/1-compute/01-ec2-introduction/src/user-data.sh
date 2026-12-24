#!/usr/bin/env bash
set -euo pipefail

dnf -y install httpd
systemctl enable --now httpd

cat <<'EOF' > /var/www/html/index.html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>EC2 Web Server</title>
</head>
<body>
  <h1>Hello From Your Web Server!</h1>
</body>
</html>
EOF
