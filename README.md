# Simple DevOps CI/CD Project (FastAPI + GitHub Actions)

This project is made for a beginner. I wrote this README like I am explaining it to someone who is new, tired, or just wants very clear steps.

## 1. What this project is

This is a **very small website + backend**:

- **Backend**: Python FastAPI
- **Frontend**: simple HTML, CSS, JavaScript
- **Tests**: pytest
- **CI/CD**: GitHub Actions
- **Deploy target**: your own Linux server (like Ubuntu)

The idea is simple:

1. You change a small text message in the code.
2. You push the change to the `master` branch on GitHub.
3. GitHub Actions automatically runs tests.
4. If tests pass, GitHub Actions connects to your server and deploys the new code.
5. Your website shows the new message.

---

## 2. What is in this folder

```text
.
├── .github/
│   └── workflows/
│       └── ci-cd.yml            # GitHub Actions pipeline (test + deploy)
├── app/
│   ├── main.py                  # FastAPI backend (THE EASY TEXT TO CHANGE IS HERE)
│   ├── templates/
│   │   └── index.html           # The web page (dashboard)
│   └── static/
│       ├── style.css            # How the page looks
│       └── script.js            # Button that calls the API
├── deploy/
│   └── fastapi-devops-app.service  # Example Linux service file for auto-start
├── tests/
│   └── test_app.py              # Simple tests
├── .gitignore
├── README.md
└── requirements.txt             # Python packages needed
```

---

## 3. The one file you will change most often

Open this file:

`app/main.py`

Find this line:

```python
DASHBOARD_MESSAGE = "Hello! This is my first DevOps CI/CD pipeline. Version 1."
```

Change the text inside the quotes. For example:

```python
DASHBOARD_MESSAGE = "Hello! I changed this text and my CI/CD deployed it. Version 2."
```

Save the file, push to `master`, and your pipeline should deploy it.

---

## 4. How the app works (simple explanation)

- `app/main.py` runs a FastAPI server.
- When you open `/`, FastAPI shows `index.html` and puts the message on the page.
- The page also has a button. When you click it, `script.js` calls `/api/message`.
- `/api/message` returns the message as JSON.
- `/health` returns `{"status":"healthy"}`. This is useful to check if the app is alive.

Think of it like this:

- **Backend** = kitchen (prepares data)
- **Frontend** = dining table (shows data nicely)
- **API** = waiter (carries data between them)

---

## 5. Run it on your own computer (Windows / Mac / Linux)

### Step 5.1 - Install Python

You need Python 3.10 or newer. Check with:

```bash
python --version
```

If that does not work, try:

```bash
python3 --version
```

### Step 5.2 - Open a terminal in this project folder

Example (Windows PowerShell):

```powershell
cd "C:\path\to\your\project"
```

### Step 5.3 - Create a virtual environment

A virtual environment is like a clean box for this project's Python packages.

**Windows PowerShell:**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Mac/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

When it is active, you usually see `(venv)` at the start of your terminal line.

### Step 5.4 - Install packages

```bash
pip install -r requirements.txt
```

### Step 5.5 - Run the app

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Now open your browser and go to:

- `http://127.0.0.1:8000` - dashboard page
- `http://127.0.0.1:8000/api/message` - API JSON
- `http://127.0.0.1:8000/health` - health check

To stop the app, press `Ctrl + C` in the terminal.

---

## 6. Run the tests

Tests are small automatic checks. They make sure the app still works.

With your virtual environment active, run:

```bash
pytest -q
```

If you see something like `3 passed`, that is good.

---

## 7. Put this project on GitHub

### Step 7.1 - Create a new empty repo on GitHub

On GitHub, create a repository. Do **not** add a README from GitHub if you already have this one locally (it can cause conflicts). 

### Step 7.2 - Initialize git locally and push

In your project folder:

```bash
git init
git add .
git commit -m "Initial commit: simple fastapi devops app"
git branch -M master
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/YOUR_REPO_NAME.git
git push -u origin master
```

Replace `YOUR_GITHUB_USERNAME` and `YOUR_REPO_NAME` with your real values.

> **Important:** This pipeline is set up for the `master` branch because you asked for it. If your repo uses `main`, either rename to `master` or change `master` to `main` in `.github/workflows/ci-cd.yml`.

---

## 8. Prepare your server (one-time setup)

This part is the "DevOps" part. Read slowly. You only do most of this once.

### What kind of server?

You need a Linux server you can SSH into (Ubuntu is common). You also need:

- Python 3 installed on server
- `git` installed on server
- `sudo` access (for restarting the service)
- Port `8000` open (or use Nginx later; keeping it simple here)

### Step 8.1 - SSH into your server

From your computer:

```bash
ssh YOUR_USER@YOUR_SERVER_IP
```

### Step 8.2 - Install basic tools on the server (Ubuntu example)

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip git
```

### Step 8.3 - Clone your repo on the server

Pick a folder. Example:

```bash
cd ~
git clone https://github.com/YOUR_GITHUB_USERNAME/YOUR_REPO_NAME.git devops-fastapi-app
cd devops-fastapi-app
```

### Step 8.4 - Create venv and install dependencies on server

```bash
python3 -m venv venv
./venv/bin/pip install --upgrade pip
./venv/bin/pip install -r requirements.txt
```

### Step 8.5 - Test run manually on server (quick check)

```bash
./venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Open `http://YOUR_SERVER_IP:8000` in your browser. If it works, press `Ctrl + C` to stop it.

---

## 9. Make the app run automatically (systemd service)

We want the app to keep running even after you close SSH. We use a **systemd service**.

### Step 9.1 - Copy and edit the service file

A sample file is in `deploy/fastapi-devops-app.service`.

Copy it to the system location:

```bash
sudo cp deploy/fastapi-devops-app.service /etc/systemd/system/fastapi-devops-app.service
```

Edit it:

```bash
sudo nano /etc/systemd/system/fastapi-devops-app.service
```

Change these placeholders:

- `YOUR_SERVER_USER` -> your real Linux username
- `/home/YOUR_SERVER_USER/devops-fastapi-app` -> real path to your repo on server

Save and exit nano: `Ctrl+O`, Enter, `Ctrl+X`.

### Step 9.2 - Start and enable the service

```bash
sudo systemctl daemon-reload
sudo systemctl enable fastapi-devops-app
sudo systemctl start fastapi-devops-app
sudo systemctl status fastapi-devops-app
```

If status shows `active (running)`, good.

Useful commands:

```bash
sudo systemctl restart fastapi-devops-app   # restart app
sudo systemctl stop fastapi-devops-app      # stop app
sudo journalctl -u fastapi-devops-app -f     # see live logs
```

### Step 9.3 - Allow the GitHub Actions user to restart the service without password

The deploy workflow runs `sudo systemctl restart fastapi-devops-app`. On a server, `sudo` usually asks for a password. GitHub Actions cannot type a password.

So we allow **only this one command** without password.

Run:

```bash
sudo visudo
```

Add this line at the bottom (replace `YOUR_SERVER_USER`):

```text
YOUR_SERVER_USER ALL=(ALL) NOPASSWD: /bin/systemctl restart fastapi-devops-app
```

Save and exit carefully. This gives permission only for that restart command, not full passwordless sudo.

---

## 10. Connect GitHub Actions to your server (Secrets)

GitHub Actions needs to know how to log in to your server. We store this info as **GitHub Secrets**.

### Step 10.1 - Create an SSH key for deployment

On your **local computer** (or any safe machine), create a key:

```bash
ssh-keygen -t ed25519 -C "github-actions-deploy" -f deploy_key
```

This creates two files:

- `deploy_key` (private key) - **SECRET**. Never share it publicly.
- `deploy_key.pub` (public key) - safe to put on server.

### Step 10.2 - Put the public key on the server

Copy the contents of `deploy_key.pub` and add it to this file on your server:

```bash
mkdir -p ~/.ssh
nano ~/.ssh/authorized_keys
```

Paste the public key on a new line, save, then set permissions:

```bash
chmod 700 ~/.ssh
chmod 600 ~/.ssh/authorized_keys
```

Test from your local machine:

```bash
ssh -i deploy_key YOUR_USER@YOUR_SERVER_IP
```

If it logs in without asking for your normal password, good.

### Step 10.3 - Add secrets in GitHub

Go to your GitHub repo:

**Settings -> Secrets and variables -> Actions -> New repository secret**

Add these secrets:

| Secret Name | What to put | Example |
|---|---|---|
| `SERVER_HOST` | Server IP or domain | `203.0.113.10` |
| `SERVER_USER` | Linux username on server | `ubuntu` |
| `SERVER_SSH_KEY` | **Entire private key** contents of `deploy_key` | starts with `-----BEGIN OPENSSH PRIVATE KEY-----` |
| `SERVER_PORT` | SSH port (usually 22) | `22` |
| `SERVER_APP_DIR` | Full path to repo on server | `/home/ubuntu/devops-fastapi-app` |

**Very important:** For `SERVER_SSH_KEY`, copy the whole private key including the BEGIN and END lines.

---

## 11. How the GitHub Actions pipeline works

The file is `.github/workflows/ci-cd.yml`.

### When it runs

- On **push to master**: runs tests, then deploys.
- On **pull request to master**: runs tests only (no deploy).

### What it does

**Job 1: Test**
1. Gets your code
2. Installs Python 3.12
3. Installs `requirements.txt`
4. Runs `pytest -q`

**Job 2: Deploy** (only after tests pass, only on push to master)
1. SSH into your server using secrets
2. Goes to your app folder
3. Pulls latest `master`
4. Installs/updates dependencies in `venv`
5. Restarts `fastapi-devops-app` service

---

## 12. Your first real CI/CD test (the fun part)

1. Open `app/main.py`
2. Change `DASHBOARD_MESSAGE` text
3. Save
4. Run these commands:

```bash
git add app/main.py
git commit -m "Update dashboard message"
git push origin master
```

5. Go to GitHub -> your repo -> **Actions** tab.
6. Watch the workflow run.
7. If it turns green, open your server URL: `http://YOUR_SERVER_IP:8000`
8. You should see your new message.

That is CI/CD in action.

---

## 13. Troubleshooting (common problems)

### "pytest not found" or packages missing
- Make sure your virtual environment is activated.
- Run `pip install -r requirements.txt` again.

### App works locally but not on server
- Check service status: `sudo systemctl status fastapi-devops-app`
- Check logs: `sudo journalctl -u fastapi-devops-app -n 100 --no-pager`
- Make sure port 8000 is open in firewall/cloud security group.

### GitHub Actions deploy fails on SSH
- Double-check all secrets: host, user, port, app dir, private key.
- Make sure the public key is in `~/.ssh/authorized_keys` on server.
- Make sure `SERVER_APP_DIR` is the correct absolute path.

### GitHub Actions fails on `sudo systemctl restart ...`
- You probably missed the `visudo` line from Step 9.3.
- Make sure the service name matches exactly: `fastapi-devops-app`.

### I pushed but nothing deployed
- Confirm you pushed to `master` (not `main`).
- Check the Actions tab for errors.
- Deploy job only runs on push, not on pull request.

### Git says "src refspec master does not match"
- Your branch might be named `main`. Run `git branch` to see.
- Either rename: `git branch -M master` or update the workflow branch.

---

## 14. What to learn next (after this works)

- Add **Nginx** as a reverse proxy (so you can use port 80/443).
- Add **HTTPS** with Let's Encrypt.
- Use **Docker** to package the app.
- Deploy to cloud services instead of a raw VM.
- Add linting/formatting (ruff, black).
- Add environment variables for config/secrets.

---

## 15. Quick command cheat sheet

```bash
# local run
python -m venv venv
.\venv\Scripts\Activate.ps1   # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

# tests
pytest -q

# git push
git add .
git commit -m "your message"
git push origin master
```

You built a real CI/CD pipeline. Small project, big concept. Keep going.
