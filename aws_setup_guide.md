# AWS Academy Learner Lab — Step-by-Step Setup Guide

## Part 1: Start the Lab & Launch EC2

### Step 1 — Start your Lab Session
1. Go to AWS Academy.
2. Open your Learner Lab course.
3. Click "Start Lab" and wait for the lab to become ready.
4. Click "AWS" to open the AWS Console.

### Step 2 — Launch an EC2 Instance
1. Search for EC2 in the AWS Console.
2. Click "Launch Instance".
3. Fill in:
   - Name: `therma-finops-worker`
   - AMI: Amazon Linux 2023
   - Instance type: `t2.micro`
   - Key pair: `vockey`
   - Network settings: allow SSH from Anywhere
4. Launch the instance.

### Step 3 — Copy the Public IP
1. Open the instance details.
2. Copy the public IPv4 address.
3. Add it to `.env` as `AWS_EC2_IP`.

---

## Part 2: Download the SSH Key

1. On the AWS Academy page, click "AWS Details".
2. Download the PEM file as `labsuser.pem`.
3. Save it in your project folder.

---

## Part 3: Set Up Docker on EC2

SSH into the EC2 instance:

```bash
ssh -i "C:\SEM6\RMS\therma-finops2\labsuser.pem" ec2-user@YOUR_EC2_IP
```

Run the following setup script:

```bash
#!/bin/bash
echo "Starting Therma-FinOps EC2 Setup..."

sudo yum update -y
sudo yum install docker -y
sudo service docker start
sudo usermod -a -G docker ec2-user

mkdir -p ~/therma-worker/logs
chmod 777 ~/therma-worker/logs
cd ~/therma-worker

cat << 'EOF' > run_worker.py
import os
import time
import math

for _ in range(3):
    math.factorial(10000)

print(f"Cloud container executing Task: {os.getenv('TASK_ID', 'unknown')}")
EOF

cat << 'EOF' > Dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY run_worker.py .
RUN mkdir -p /app/logs
CMD ["python", "run_worker.py"]
EOF

sudo docker build -t therma-finops-worker:latest .

echo "Setup Complete! Worker is ready."
```

---

## Part 4: Run the Project

```bash
python main.py
```

---

## Quick Troubleshooting

- `Connection refused` → check EC2 security groups.
- `Permission denied (publickey)` → wrong or expired PEM key.
- `Docker: command not found` → rerun the setup script.
