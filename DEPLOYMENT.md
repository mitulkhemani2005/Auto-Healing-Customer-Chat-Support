# AWS EC2 Free Tier Deployment Guide

Deploy the **Auto-Healing Customer Support Service** (FastAPI + WebSockets + Groq AI + SQLite) to **AWS EC2 Free Tier** (`t2.micro` or `t3.micro`).

---

## 📋 Prerequisites
1. An **AWS Account** (Free Tier gives 750 hours/month of `t2.micro`/`t3.micro`).
2. GitHub repository containing your project code.

---

## 🚀 Step 1: Launch EC2 Instance on AWS

1. Log into **AWS Management Console** -> Go to **EC2** -> Click **Launch Instance**.
2. **Name**: `autoshield-support-server`
3. **AMI (OS)**: Select `Ubuntu 24.04 LTS` (Free Tier Eligible).
4. **Instance Type**: Select `t2.micro` (or `t3.micro`).
5. **Key Pair**: Select or create a key pair (e.g. `autoshield-key.pem`) and download it.
6. **Network Settings (Security Group)**:
   - Check ✅ **Allow SSH traffic from anywhere** (Port 22)
   - Check ✅ **Allow HTTP traffic from the internet** (Port 80)
   - Check ✅ **Allow HTTPS traffic from the internet** (Port 443)
   - Add Custom TCP Rule: **Port 8000** (Anywhere `0.0.0.0/0`)
7. Click **Launch Instance**.

---

## 💻 Step 2: Connect to EC2 & Install Dependencies

Open your local terminal and SSH into your EC2 instance:
```bash
ssh -i "autoshield-key.pem" ubuntu@<YOUR_EC2_PUBLIC_IP>
```

Once connected, update packages and install Python & Nginx:
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install python3-pip python3-venv git nginx -y
```

---

## 📁 Step 3: Clone Code & Setup Virtual Environment

```bash
# 1. Clone repository
git clone https://github.com/<YOUR_USERNAME>/Auto_Healing_Customer_Support_Service.git
cd Auto_Healing_Customer_Support_Service

# 2. Create Python virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install requirements & Groq SDK
pip install -r requirements.txt
pip install groq uvicorn gunicorn

# 4. Create .env file for GROQ_API_KEY
cat <<EOT > .env
GROQ_API_KEY=your_groq_api_key_here
EOT
```

---

## ⚙️ Step 4: Configure Background Service (Systemd)

Create a systemd service so FastAPI runs 24/7 in the background and restarts automatically if the server reboots:

```bash
sudo nano /etc/systemd/system/autoshield.service
```

Paste the following configuration:
```ini
[Unit]
Description=AutoShield FastAPI Customer Support Engine
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/Auto_Healing_Customer_Support_Service
ExecStart=/home/ubuntu/Auto_Healing_Customer_Support_Service/venv/bin/uvicorn main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

Save and exit (`Ctrl+O`, `Enter`, `Ctrl+X`).

Start and enable the service:
```bash
sudo systemctl daemon-reload
sudo systemctl start autoshield
sudo systemctl enable autoshield
```

Verify service status:
```bash
sudo systemctl status autoshield
```

---

## 🌐 Step 5: Configure Nginx Reverse Proxy with WebSocket Support

Configure Nginx to route Port 80 (HTTP) to FastAPI Port 8000 and handle WebSockets:

```bash
sudo nano /etc/nginx/sites-available/default
```

Replace the file content with:
```nginx
server {
    listen 80;
    server_name _;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "Upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

Test & restart Nginx:
```bash
sudo nginx -t
sudo systemctl restart nginx
```

---

## 🎉 Step 6: Test Your Live App!

Open your browser and navigate to:
```text
http://<YOUR_EC2_PUBLIC_IP>/
```

- **Customer Chat Portal**: `http://<YOUR_EC2_PUBLIC_IP>/customer`
- **Agent Control Room**: `http://<YOUR_EC2_PUBLIC_IP>/agent`

---

## 💡 Optional: Free SSL Certificate (HTTPS)

If you have a free domain name (e.g. from DuckDNS or Cloudflare):
```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d yourdomain.com
```
