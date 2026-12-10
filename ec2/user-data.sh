#!/bin/bash
dnf update -y
dnf install -y httpd
systemctl enable httpd
systemctl start httpd

cat > /var/www/html/index.html <<'EOF'
<!DOCTYPE html>
<html>
<head>
    <title>AWS Cloud Deployment Capstone</title>
</head>
<body>
    <h1>AWS Cloud Deployment Capstone</h1>
    <p>Successfully deployed using Amazon EC2.</p>
</body>
</html>
EOF
