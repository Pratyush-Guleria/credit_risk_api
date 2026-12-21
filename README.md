[![Test and Push](https://github.com/Pratyush-Guleria/credit_risk_api/actions/workflows/ci.yaml/badge.svg?branch=main)](https://github.com/Pratyush-Guleria/credit_risk_api/actions/workflows/ci.yaml)

[![CT pipeline](https://github.com/Pratyush-Guleria/credit_risk_api/actions/workflows/train.yaml/badge.svg?branch=main)](https://github.com/Pratyush-Guleria/credit_risk_api/actions/workflows/train.yaml)

# 💳 Credit Risk Prediction API
An end-to-end Machine Learning application built using **Python, Scikit-learn, FastAPI, Docker, and GitHub Actions**.

The application accepts basic financial information, processes it using a trained Machine Learning model, and returns a credit-risk prediction along with an estimated default probability.

It is containerized using Docker and distributed through GitHub Container Registry (GHCR), so users can run it without manually installing Python or its dependencies.

---

## 🔭 About This Project & What's Next

I use this repository not only to build a Machine Learning application but also to experiment with new tools and technologies as I learn them.

Whenever I learn something new, I first practise it through small experiments and then look for ways to apply it to the project.

For example, while learning GitHub Actions, I started with small workflows and gradually moved towards automated testing, Docker image publishing, and scheduled model retraining.

I follow the same approach with every new technology: learn it, experiment with it, and apply what makes sense to the project.

I'm currently learning **AWS**, and once I'm comfortable with it, I plan to explore ways to use AWS services in this application.

This repository will keep evolving as I learn and build new things.

---

## ✨ Features

- **Machine Learning:** Random Forest Classifier with a Scikit-learn Pipeline.
- **Hyperparameter Tuning:** GridSearchCV.
- **Data Generation:** Python scripts for generating training and holdout datasets.
- **Application:** FastAPI for accepting inputs and returning predictions.
- **Input Validation:** Pydantic.
- **Model Serialization:** Joblib.
- **Code Quality:** Ruff.
- **Automated Testing:** Pytest.
- **Containerization:** Multi-stage Dockerfile with a non-root runtime user.
- **Docker Compose:** Simplified application deployment.
- **Multi-Architecture Builds:** AMD64 and ARM64.
- **CI/CD:** Automated testing, image building, and publishing.
- **Continuous Training (CT):** Scheduled retraining and candidate model evaluation.
- **Deployment Automation:** Bash deployment script.
- **Persistent Logging:** Docker named volumes.
- **API Documentation:** Interactive Swagger UI.

---

## 🏛️ System Architecture

The project is divided into three main parts. Each has its own responsibility.

```text
                 CREDIT RISK PREDICTION SYSTEM
                              |
              +---------------+---------------+
              |               |               |
              |               |               |
         APPLICATION     MODEL TRAINING    AUTOMATION
              |               |               |
         +----------+    +----------+    +----------+
         | FastAPI  |    | Generate |    | GitHub   |
         |          |    | Data     |    | Actions  |
         +----------+    +----------+    +----------+
              |               |               |
         +----------+    +----------+    +----------+
         | Load     |    | Train    |    | CI/CD    |
         | Model    |    | Model    |    |          |
         +----------+    +----------+    +----------+
              |               |               |
         +----------+    +----------+    +----------+
         | Generate |    | Compare  |    | CT       |
         | Prediction|   | Models   |    |          |
         +----------+    +----------+    +----------+
              |               |               |
              |               |               |
              +---------------+---------------+
                              |
                     +------------------+
                     | Docker / Compose |
                     | GHCR              |
                     +------------------+
```

**Application:** Accepts user information, loads the trained model, and returns predictions.

**Model Training:** Generates datasets, trains new models, and compares candidate models against the existing model.

**Automation:** Uses GitHub Actions to automate testing, Docker image publishing, and scheduled model retraining.

---

## 🔄 How a Prediction Request Works

Ever wondered what actually happens after you click **Execute** in Swagger UI?

Here is the complete journey of a prediction request through the application.

```text
              +----------------------+
              |         USER         |
              +----------------------+
                         |
                         |
              +----------------------+
              | Sends Prediction     |
              | Request              |
              +----------------------+
                         |
                         |
              +----------------------+
              |    POST /predict     |
              |    FastAPI           |
              +----------------------+
                         |
                         |
              +----------------------+
              |   Pydantic           |
              |   Input Validation   |
              +----------------------+
                         |
                   Valid Input?
                    /       \
                  NO         YES
                  |           |
          +---------------+   |
          | Validation    |   |
          | Error (422)   |   |
          +---------------+   |
                              |
                   +----------------------+
                   | Load / Access        |
                   | Trained Model        |
                   +----------------------+
                              |
                              |
                   +----------------------+
                   | Model Prediction     |
                   | and Probability      |
                   +----------------------+
                              |
                              |
                   +----------------------+
                   | Prepare JSON         |
                   | Response             |
                   +----------------------+
                              |
                              |
                   +----------------------+
                   | Response Returned    |
                   | to User              |
                   +----------------------+
```

In simple terms:

1. The user submits income, credit score, and existing loans.
2. FastAPI receives the request through the `/predict` endpoint.
3. Pydantic checks whether the submitted information satisfies the input requirements.
4. The application passes the validated information to the trained Machine Learning model.
5. The model generates a prediction and an estimated default probability.
6. FastAPI returns the result as a JSON response.

If the submitted information fails validation, the application returns a validation error instead of generating a prediction.

The trained model is loaded by the application for inference; it is not retrained every time someone makes a request.
---

## 📊 What Does the Application Do?

The application accepts three input features:

| Input | Description | Validation |
|---|---|---|
| `income` | Applicant's income | Greater than 0 |
| `credit_score` | Applicant's credit score | Between 300 and 900 |
| `existing_loans` | Number of existing loans | 0 or greater |

Based on these inputs, it returns:

| Output | Description |
|---|---|
| `Prediction` | `Defaulter` or `Normal Person` |
| `Defaulter_Percentage` | Estimated default probability in percentage |

---

## 📂 Project Structure

The repository is organized into separate directories so that application code, training scripts, tests, and deployment files remain manageable.

```text
credit_risk_api/
│
├── .github/
│   └── workflows/
│       ├── ci.yaml
│       └── train.yaml
│
├── app/
│   ├── model/
│   │   └── credit_risk_final_model.pkl
│   │
│   └── main.py
│
├── scripts/
│   └── deploy.sh
│
├── tests/
│   └── test_api.py
│
├── training/
│   ├── generate_data.py
│   ├── train_model.py
│   └── compare.py
│
├── .dockerignore
├── .gitignore
├── compose.yaml
├── Dockerfile
├── README.md
├── requirements.txt
└── requirements-dev.txt
```

### What does each directory contain?

| File / Directory | Responsibility |
|---|---|
| `app/` | Application code and the currently used trained model. |
| `app/main.py` | Handles incoming requests and predictions. |
| `app/model/` | Stores the model used by the application. |
| `tests/` | Automated API tests. |
| `training/` | Dataset generation, model training, and candidate comparison scripts. |
| `scripts/` | Deployment automation. |
| `.github/workflows/` | CI/CD and Continuous Training workflows. |
| `Dockerfile` | Instructions for building the application image. |
| `compose.yaml` | Docker Compose configuration. |
| `requirements.txt` | Application dependencies. |
| `requirements-dev.txt` | Development and testing dependencies. |
| `.gitignore` | Files and directories excluded from Git tracking. |
| `.dockerignore` | Files excluded from the Docker build context. |

### Generated files (not tracked by Git)

Some directories are created during training and deployment-related operations. They are intentionally excluded from GitHub through `.gitignore`.

```text
credit_risk_api/
│
├── data/
│   ├── train.csv
│   └── holdout.csv
│
└── candidate/
    └── model.pkl
```

- `data/` contains the generated training and holdout datasets.
- `candidate/` contains the newly trained candidate model.

These files are generated locally or during workflow execution. They are not committed to the repository.

---

## ⚙️ Automated Workflows

The project currently has two GitHub Actions workflows.

### 1. CI/CD — Testing and Docker Publishing

**File:** `.github/workflows/ci.yaml`

This workflow automates testing, Docker image verification, and publishing.

It runs on:

- Pushes to the `main` branch.
- Version tags matching `v*`.
- Pull requests targeting `main`.

Markdown and documentation-only changes are excluded from the configured triggers.

The workflow contains three jobs.

**Job 1 — Test**

- Sets up Python 3.12.
- Installs application and development dependencies.
- Runs Ruff for code quality checks.
- Runs Pytest for automated testing.

**Job 2 — Docker**

Runs after the test job succeeds.

- Builds the Docker image.
- Starts the application container.
- Checks the application's health.
- Sends a sample prediction request.
- Displays container logs if the job fails.

**Job 3 — Publish**

Runs after both previous jobs succeed.

- Configures Docker Buildx and QEMU.
- Authenticates with GitHub Container Registry.
- Builds images for `linux/amd64` and `linux/arm64`.
- Publishes the images to GHCR when the event allows publishing.

Pull requests run the testing and Docker verification jobs, but do not push images.

The workflow generates image tags using commit SHA, version tags, and `latest` on the default branch.

#### CI/CD Architecture

```text
                 CI/CD WORKFLOW
                       |
               +---------------+
               | Trigger       |
               | Push / PR /   |
               | Version Tag   |
               +---------------+
                       |
               +---------------+
               | JOB 1         |
               | TEST          |
               +---------------+
                       |
               +---------------+
               | Python Setup  |
               | Dependencies  |
               +---------------+
                       |
               +---------------+
               | Ruff + Pytest |
               +---------------+
                       |
                    SUCCESS
                       |
               +---------------+
               | JOB 2         |
               | DOCKER        |
               +---------------+
                       |
               +---------------+
               | Build Image   |
               +---------------+
                       |
               +---------------+
               | Start Container|
               +---------------+
                       |
               +---------------+
               | Health Check  |
               | Smoke Test    |
               +---------------+
                       |
                    SUCCESS
                       |
               +---------------+
               | JOB 3         |
               | PUBLISH       |
               +---------------+
                       |
               +---------------+
               | Buildx + QEMU |
               +---------------+
                       |
               +---------------+
               | AMD64 + ARM64 |
               +---------------+
                       |
               +---------------+
               | Push to GHCR  |
               +---------------+
```

### 2. Continuous Training (CT)

**File:** `.github/workflows/train.yaml`

This workflow handles automated model retraining and candidate evaluation.

It runs automatically on the first day of every month at 03:30 UTC. It can also be triggered manually through GitHub Actions.

Unlike the CI/CD workflow, this one focuses on the Machine Learning model itself.

#### How does it work?

**Step 1 — Generate new datasets**

The `generate_data.py` script generates two new datasets on every workflow run:

| Dataset | Records | Purpose |
|---|---:|---|
| `train.csv` | 1,600 | Training the candidate model. |
| `holdout.csv` | 400 | Evaluating the candidate model. |

The records are generated programmatically using random data generation. They are not manually hardcoded datasets.

The workflow also uses different seeds for generating the datasets on each run.

**Step 2 — Train a candidate model**

`train_model.py` trains a new model using the 1,600 training records.

The newly trained model is stored separately inside the `candidate/` directory.

This is called the candidate model because it has not yet been accepted as the replacement for the existing model.

**Step 3 — Compare both models**

`compare.py` evaluates the candidate against the current model using the holdout dataset.

The candidate must achieve an improvement of at least `0.01` in the configured evaluation score to qualify for promotion.

**Step 4 — Promotion decision**

There are two possible outcomes:

- **Candidate qualifies:** The workflow uploads the candidate model as a GitHub Actions artifact named `promoted-model`.
- **Candidate does not qualify:** The existing model remains the accepted model.

In other words, training a new model does not automatically make it the new model used by the application. It first needs to pass the comparison.

#### CT Architecture

```text
                 CONTINUOUS TRAINING
                         |
                +------------------+
                | Monthly Schedule |
                | Manual Trigger   |
                +------------------+
                         |
                +------------------+
                | Generate Data    |
                | generate_data.py |
                +------------------+
                         |
              +----------+----------+
              |                     |
       +--------------+      +--------------+
       | Training     |      | Holdout      |
       | 1,600 Rows   |      | 400 Rows     |
       +--------------+      +--------------+
              |                     |
              |                     |
       +--------------+             |
       | Train Model  |             |
       | train_model  |             |
       +--------------+             |
              |                     |
       +--------------+             |
       | Candidate    |             |
       | Model        |             |
       +--------------+             |
              |                     |
              +----------+----------+
                         |
                +------------------+
                | compare.py       |
                | Model Comparison |
                +------------------+
                         |
                +------------------+
                | Improvement >=   |
                | 0.01 ?           |
                +------------------+
                     |         |
                    YES        NO
                     |         |
             +-----------+ +-----------+
             | Upload    | | Keep      |
             | Model     | | Existing  |
             | Artifact  | | Model     |
             +-----------+ +-----------+
```

**A note about promotion:** The workflow uploads a qualifying model as an artifact. It does not automatically replace the model currently used by the running application.

---

## 🚀 Getting Started

You don't need to install Python, Scikit-learn, or any project dependencies.

All you need is Docker.

### 1. Install Docker

Download and install Docker Desktop:

[Download Docker Desktop](https://www.docker.com/products/docker-desktop/)

Linux users can use Docker Engine with the Docker Compose plugin.

After installation, make sure Docker is running.

### 2. Download the Repository

You can use either method.

**Option A — Download ZIP**

1. Open this repository on GitHub.
2. Click the green **Code** button.
3. Select **Download ZIP**.
4. Extract the downloaded file.
5. Open a terminal inside the extracted `credit_risk_api` folder.

**Option B — Clone Using Git**

```bash
git clone https://github.com/Pratyush-Guleria/credit_risk_api.git

cd credit_risk_api
```

### 3. Start the Application

Inside the project directory, run:

```bash
docker compose up -d
```

Docker Compose will pull the configured application image from GHCR if it is not already available locally and start the application.

An internet connection is required for the initial image download.

### 4. Verify the Application

Open your browser and visit:

**Interactive API Documentation:**

http://localhost:8000/docs

**Health Check:**

http://localhost:8000/health

A successful health check returns:

```json
{
  "status": "healthy",
  "model_loaded": true
}
```

---

## 🧪 Making a Prediction

You can make predictions directly through Swagger UI.

1. Open http://localhost:8000/docs.
2. Find the `POST /predict` endpoint.
3. Expand it.
4. Click **Try it out**.
5. Enter the following sample input:

```json
{
  "income": 50000,
  "credit_score": 600,
  "existing_loans": 2
}
```

6. Click **Execute**.

The application returns a JSON response similar to:

```json
{
  "Prediction": "Defaulter",
  "Defaulter_Percentage": 68.5
}
```

*This is an illustrative response. Actual predictions and probability values depend on the trained model and submitted information.*

---

## 📡 Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks application health and model loading status. |
| POST | `/predict` | Generates a credit-risk prediction. |

---

## 🐳 Docker Image

The application is published through GitHub Container Registry.

**Image repository:**

```text
ghcr.io/pratyush-guleria/credit_risk_api
```

The published images support:

- `linux/amd64`
- `linux/arm64`

Docker Compose handles pulling and running the configured image.

---

## Deployment Script

The repository also includes a Bash deployment script:

```text
scripts/deploy.sh
```

It accepts a Docker image tag and automates the deployment process.

The script includes:

- Pulling the requested image.
- Checking the previously running image.
- Recreating the application container.
- Checking application health.
- A dry-run mode to preview commands without executing them.
- Rollback handling using the previously running image if the new deployment fails its health check.

---

## 🛑 Stopping the Application

To stop the application:

```bash
docker compose down
```

This stops and removes the application container and its associated network.

The named volume containing prediction logs is retained.

To also remove the stored logs:

```bash
docker compose down -v
```

This permanently removes the Compose-managed named volume and its stored logs.

---

## ⚠️ Limitations

This project is intended for learning and experimentation. It is not designed for real-world financial or lending decisions.

- **Synthetic Data:** The model is trained using programmatically generated data, not actual financial records.
- **Limited Generalization:** Synthetic data cannot represent the complexity and diversity of real-world loan applicants.
- **Probability Interpretation:** The returned default probability is a model-generated estimate and has not been validated or calibrated for real-world lending decisions.
- **Evaluation Limitations:** Improvement on a generated holdout dataset does not guarantee better performance on real-world financial data.
- **Not for Financial Decisions:** Predictions must not be used to approve or reject actual loan applications.

The primary objective is to understand how different parts of a Machine Learning application fit together, from model training to deployment and automation.

---


## 👨‍💻 Author

**Pratyush Guleria**

GitHub: [@Pratyush-Guleria](https://github.com/Pratyush-Guleria)