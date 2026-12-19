[![Artifacts-Deploy](https://github.com/Pratyush-Guleria/credit_risk_api/actions/workflows/deploy.yaml/badge.svg?branch=main)](https://github.com/Pratyush-Guleria/credit_risk_api/actions/workflows/deploy.yaml)

# 💳 Credit Risk Prediction API

An end-to-end Machine Learning inference application built using **Python, Scikit-learn, FastAPI, and Docker**.

This application demonstrates how a trained Machine Learning model can be deployed and accessed through an API. Users can submit basic financial information and receive a classification prediction along with an estimated default probability.

The application is containerized using Docker and distributed through GitHub Container Registry (GHCR), making it easy to run without manually installing Python or Machine Learning dependencies.

> **Who is this README for?**
>
> This guide is exclusively for users who want to download and run this application on their own computers. You do not need prior knowledge of Python, Machine Learning, FastAPI, or Docker development. Just follow the instructions below to get the application running!

---

## ✨ Features

- **Machine Learning:** Random Forest Classifier with a Scikit-learn Pipeline.
- **Hyperparameter Tuning:** GridSearchCV for model parameter selection.
- **REST API:** FastAPI endpoints for health checks and predictions.
- **Input Validation:** Pydantic validates incoming user inputs.
- **Model Serialization:** Joblib for saving and loading the trained model.
- **Automated Testing:** Pytest-based API testing.
- **Containerization:** Multi-stage Dockerfile with a non-root runtime user.
- **Docker Compose:** Simplified application deployment.
- **Persistent Logging:** Stores prediction logs using Docker named volumes.
- **Interactive Documentation:** Swagger UI for testing API endpoints.

---

## 📊 What Does This Application Do?

The application accepts three input features:

| Input Feature | Data Type | Validation |
|---|---|---|
| `income` | Float | Greater than 0 |
| `credit_score` | Integer | Between 300 and 900 |
| `existing_loans` | Integer | Greater than or equal to 0 |

Based on these inputs, the application returns:

| Output | Description |
|---|---|
| `Prediction` | `Defaulter` or `Normal Person` |
| `Defaulter_Percentage` | Estimated default probability expressed as a percentage |

---

## 🚀 Getting Started

You don't need to install Python, Scikit-learn, or any other project dependencies.

All you need is Docker.

### 1. Prerequisites

Download and install Docker Desktop:

**[Download Docker Desktop](https://www.docker.com/products/docker-desktop/)**

Docker Desktop is available for Windows and macOS. Linux users can use Docker Engine with the Docker Compose plugin.

After installation:

1. Open Docker Desktop.
2. Wait until the Docker engine is running.
3. Open your terminal (Command Prompt, PowerShell, macOS Terminal, or Linux terminal).

### 2. Download the Project

Choose either of the following methods.

#### Option A: Download ZIP (No Git Required)

1. Open this repository on GitHub.
2. Click the green **Code** button.
3. Select **Download ZIP**.
4. Once downloaded, extract the ZIP file.
5. Open a terminal inside the extracted `credit_risk_api` folder.

You now have the project files on your computer!

#### Option B: Clone Using Git

If Git is already installed on your computer, open your terminal and execute:

```bash
git clone https://github.com/Pratyush-Guleria/credit_risk_api.git
```

Navigate into the downloaded project directory:

```bash
cd credit_risk_api
```

**Note:** Both methods provide the project files needed to run the application. Choose whichever method is more convenient.

### 3. Start the Application

Make sure Docker Desktop is running.

Inside the project directory, execute:

```bash
docker compose up -d
```

Docker Compose will pull the pre-built application image from GitHub Container Registry (GHCR), if it is not already available locally, and start the application.

**Note:** An internet connection is required for the initial image download.

### 4. Verify the Application

Once the container starts, open your browser.

**Interactive API Documentation (Swagger UI):**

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

This confirms that the application is running and the trained model has been loaded.


---

## 🧪 How to Make a Prediction

You can interact with the application directly through Swagger UI. No additional software is required.

1. Open http://localhost:8000/docs.
2. Locate the `POST /predict` endpoint.
3. Expand the endpoint.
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

The API will process your input and return a JSON response containing the classification prediction and estimated default probability.

**Example response format:**

```json
{
  "Prediction": "Defaulter",
  "Defaulter_Percentage": 68.5
}
```

*The response above is illustrative. Actual predictions and probability values depend on the trained model and submitted inputs.*

---

## 📡 Available API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks application health and model loading status |
| POST | `/predict` | Generates a credit-risk classification prediction |

For interactive API documentation, visit:

http://localhost:8000/docs

---

## 🐳 Docker Image

The application image is published through GitHub Container Registry.

**Image Repository:**

```text
ghcr.io/pratyush-guleria/credit_risk_final_model:v1
```

Docker Compose automatically pulls the image when required by the configured pull policy.

The published image is intended to support `linux/amd64` and `linux/arm64` architectures, subject to the published image manifest.

---

## 🛑 Stopping the Application

When you finish using the application, execute:

```bash
docker compose down
```

This stops and removes the application container and its associated Compose network.

**Note:** The named Docker volume containing prediction logs is retained, so logs remain available if you start the application again.

To also remove the stored log volume, execute:

```bash
docker compose down -v
```

This permanently removes the Compose-managed named volume and its stored logs.

---

## ⚠️ Limitations & Disclaimer

**This is an educational practice project and is not intended for real-world financial or lending decisions.**

- **Synthetic Dataset:** The model is trained using a small, hardcoded dataset containing only 20 records.
- **Limited Generalization:** The dataset does not represent real-world financial behaviour or the diversity of actual loan applicants.
- **Probability Interpretation:** The returned probability is a model-generated estimate and has not been validated or calibrated for real-world lending decisions.
- **Not for Financial Decisions:** Predictions must not be used to approve or reject actual loan applications.

The primary objective of this project is to demonstrate an end-to-end Machine Learning deployment workflow, including model training, serialization, API development, automated testing, and Docker-based deployment.

---

## 👨‍💻 Author

**Pratyush Guleria**

GitHub: [@Pratyush-Guleria](https://github.com/Pratyush-Guleria)

---

⭐ If you find this project interesting or useful, consider giving the repository a star!

