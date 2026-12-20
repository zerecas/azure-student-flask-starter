# Azure for Students — Free Flask Starter Template

A minimal Python **Flask** starter repository ready to deploy to **Azure App Service (Free F1 Tier, Linux)** using student credits—no credit card required.

## Prerequisites
- **Cloud Credits:** Claim $100 in student credits via [Azure for Students](https://azure.microsoft.com/free/students/?wt.mc_id=studentamb_701886).
- **Editor:** Download [Visual Studio Code](https://code.visualstudio.com/download/?wt.mc_id=studentamb_701886) with the **Python** and **Azure Tools** extensions.
- **Python:** Python **3.14 or higher** is recommended to match the current Azure App Service quickstart (Flask 3.1.3 supports Python 3.9+).

## Run Locally

```bash
git clone [https://github.com/zerecas/azure-student-flask-starter.git](https://github.com/zerecas/azure-student-flask-starter.git)
cd azure-student-flask-starter
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
flask run
```

**Windows (Command Prompt):**
```bash
py -m venv .venv
.venv\scripts\activate
pip install -r requirements.txt
flask run
```

Open `http://localhost:5000` in your browser to view the app, and visit `/health` for the JSON status endpoint.

## Deploy to Azure App Service (Free F1 Tier)
> Note: New Python deployments on Azure App Service run on **Linux** only. App Service automatically detects Flask apps exposing `app = Flask(__name__)` and launches them with Gunicorn—no custom startup command is needed.

1. Create a single Resource Group (for example, `rg-learning-test`) so you can delete all test resources in one click later.
2. In VS Code, open the **Azure Tools** extension (or go to App Services in the Azure Portal) and create a new **Web App** using **Python 3.14 (Linux)** and the **Free (F1)** tier described in [Azure App Service plans](https://learn.microsoft.com/azure/app-service/overview-hosting-plans?wt.mc_id=studentamb_701886).
3. Follow the official [Quickstart: Deploy a Python (Django, Flask, or FastAPI) web app to Azure](https://learn.microsoft.com/azure/app-service/quickstart-python/?wt.mc_id=studentamb_701886) to deploy your repository.

## Helpful References
- [Configure Linux Python Apps — Azure App Service](https://learn.microsoft.com/azure/app-service/configure-language-python?wt.mc_id=studentamb_701886)
- [Microsoft Learn — Free Cloud & AI Training](https://learn.microsoft.com/training/?wt.mc_id=studentamb_701886)
