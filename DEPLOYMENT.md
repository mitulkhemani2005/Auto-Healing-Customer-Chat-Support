# AWS EC2 Backend + Vercel Frontend Deployment Guide

Deploy your **FastAPI Backend + WebSockets** on **AWS EC2 Free Tier** and your **Frontend Portal** on **Vercel** (100% Free).

---

## Part A: Deploy Backend on AWS EC2 Free Tier

Follow Steps 1–5 below to set up your FastAPI backend on AWS EC2.

### Step 1: Launch EC2 Instance on AWS
1. Log into **AWS Console** -> Go to **EC2** -> Click **Launch Instance**.
2. **Name**: `autoshield-backend`
3. **OS**: `Ubuntu 24.04 LTS` (Free Tier Eligible)
4. **Instance Type**: `t2.micro` or `t3.micro`
5. **Key Pair**: Download key pair `.pem` file.
6. **Network Settings (Security Group)**:
   - Allow SSH (Port 22)
   - Allow HTTP (Port 80)
   - Allow Custom TCP: **Port 8000** (Anywhere `0.0.0.0/0`)
7. Launch Instance.

### Step 2: SSH into EC2 & Install Dependencies
```bash
ssh -i "autoshield-key.pem" ubuntu@<YOUR_EC2_PUBLIC_IP>
```
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install python3-pip python3-venv git nginx -y
```

### Step 3: Clone Code & Setup Environment
```bash
git clone https://github.com/<YOUR_USERNAME>/Auto_Healing_Customer_Support_Service.git
cd Auto_Healing_Customer_Support_Service

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install groq uvicorn gunicorn

cat <<EOT > .env
GROQ_API_KEY=your_groq_api_key_here
EOT
```

### Step 4: Setup Systemd Background Service
```bash
sudo nano /etc/systemd/system/autoshield.service
```
Paste:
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
Enable service:
```bash
sudo systemctl daemon-reload
sudo systemctl start autoshield
sudo systemctl enable autoshield
```

### Step 5: Configure Nginx (Reverse Proxy & WebSockets)
```bash
sudo nano /etc/nginx/sites-available/default
```
Paste:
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
Restart Nginx:
```bash
sudo nginx -t
sudo systemctl restart nginx
```

---

## Part B: Deploy Frontend on Vercel (100% Free)

1. **Push your code to GitHub** (make sure `vercel.json` is in the root directory).
2. Go to **[Vercel.com](https://vercel.com/)** and log in with your GitHub account.
3. Click **Add New** -> **Project**.
4. Select your **`Auto_Healing_Customer_Support_Service`** GitHub repository.
5. Keep **Framework Preset** as `Other` (or `HTML/CSS`).
6. Click **Deploy**.
7. Once deployed, open your live Vercel URL (e.g. `https://auto-healing-support.vercel.app/`).
8. Click **`⚙️ Server URL`** in the header bar of your Vercel app and paste your AWS EC2 backend address:
   ```text
   http://<YOUR_EC2_PUBLIC_IP>
   ```
   *(e.g., `http://54.210.12.34`)*

Your Vercel frontend will now seamlessly talk to your AWS EC2 backend via REST & WebSockets! 🚀
