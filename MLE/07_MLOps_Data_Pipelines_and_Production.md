# Chapter 7: MLOps, Data Pipelines & Production AI
### Transforming Jupyter Notebook Experiments into Resilient Enterprise Systems

> **Prerequisite Knowledge**: None. We explain why running code on an engineer’s laptop is completely different from running it in a 24/7 business, how MLflow tracks experiments, and how Docker and automated pipelines keep AI systems alive.

---

## 1. The 95/5 Rule: Why ML Code is Only 5% of the Job

Google published a landmark computer science paper titled *"Hidden Technical Debt in Machine Learning Systems"*. They discovered that in real production AI systems:

```
+-------------------------------------------------------------------------+
|                  THE REALITY OF PRODUCTION ML SYSTEMS                   |
|                                                                         |
|  [ Data Ingestion & Verification ]   [ Feature Extraction & ETL ]       |
|  [ Infrastructure Serving ]          [ Data Annotation Quality ]        |
|                                                                         |
|                     +-----------------------+                           |
|                     |  ML Model Code (5%)   |                           |
|                     +-----------------------+                           |
|                                                                         |
|  [ Experiment Tracking (MLflow) ]    [ Observability (LangSmith) ]      |
|  [ Containerization (Docker) ]       [ Load Balancing (Nginx) ]         |
+-------------------------------------------------------------------------+
```

* Anyone can write 10 lines of code to train a toy model in a Jupyter Notebook.
* An **Applied Machine Learning Engineer** builds the surrounding **95% of engineering infrastructure** that makes the model trustworthy, fast, scalable, and self-updating.

---

## 2. Automated Multi-Stage Data Pipelines (Walmart Experience)

### The Problem:
At Walmart, camera images arrive 24/7 from hundreds of store shelves, warehouse conveyor belts, and suppliers.
* Some images are corrupted or blurry.
* Some images have incorrect orientation or missing metadata.
* Uncurated data poisons the neural network during retraining.

### Akhilesh's Multi-Stage Data Ingestion Workflow:

```mermaid
flowchart LR
    Sources[Multi-Source Data Ingestion] --> Validate[Stage 1: Validation & Deduplication]
    Validate --> Filter[Stage 2: Edge Case & Quality Filter]
    Filter --> AutoLabel[Stage 3: Pre-annotation & Augmentation]
    AutoLabel --> Store[(Curated Training Lake)]
    Store --> Retrain[Retrain Ultralytics OBB Model]
    Retrain --> Eval{mAP50-95 Improved?}
    Eval -- Yes --> Deploy[Deploy via ONNX to Production]
    Eval -- No --> Alert[Flag for Human Review]
```

1. **Automated Validation**: Checks resolution, lighting, file integrity, and eliminates duplicate frames.
2. **Edge Case Mining**: Automatically flags images where the previous model had low confidence (e.g., packages occluded under unusual shadows).
3. **Continuous Retraining Loop**: Adding these difficult edge cases directly into the next training cycle was what pushed the model's `mAP50-95` up by **7%**.

---

## 3. Experiment Tracking & Model Registry with MLflow

When training dozens of neural networks over months, how do you remember:
* Which model had the best learning rate?
* Which dataset version was used?
* Which model is currently running in production?

### How MLflow Solves This:
```
Experiment: "OBB_Retail_V4"
-----------------------------------------------------------------
Run ID   | Backbone | Batch Size | Learning Rate | mAP50-95 | Status
---------+----------+------------+---------------+----------+--------
run_001  | ResNet50 | 32         | 0.001         | 0.621    | Failed
run_002  | DarkNet  | 64         | 0.0005        | 0.684    | Archived
run_003  | YOLOv8x  | 64         | 0.0003        | 0.742    | PRODUCTION (Staged)
-----------------------------------------------------------------
```

* **MLflow Tracking**: Automatically logs hyper-parameters (learning rates, batch sizes), loss curves, and evaluation metrics at every epoch.
* **MLflow Model Registry**: Acts as a strict gatekeeper between testing and deployment:
  * `Staging`: The model is being tested on canary traffic.
  * `Production`: The active model serving live predictions.
  * `Archived`: Old models kept for instant zero-downtime rollbacks if an issue arises.

---

## 4. Containerization with Docker & Cloud Infrastructure

### The Classic Bug: "It Worked on My Laptop!"
Deep learning relies on fragile combinations of hardware and software:
* Linux OS kernel version
* NVIDIA GPU driver version (e.g., Driver 535)
* CUDA compilation library (e.g., CUDA 12.2)
* cuDNN (Deep Neural Network acceleration primitives)
* PyTorch / Python package versions

If even one minor patch differs between the developer's laptop and the cloud server, the model crashes with cryptic memory faults.

### How Docker Fixes It:
A **Docker Container** packages the entire environment—the Python code, libraries, CUDA binaries, and OS configuration—into a single immutable image:
```dockerfile
# Production ML Container Blueprint
FROM nvidia/cuda:12.2.0-runtime-ubuntu22.04
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "app.api:server", "--host", "0.0.0.0", "--port", "8000"]
```
* Runs identically on an engineer’s workstation, an **AWS EC2 GPU instance (G4dn/P3)**, or a **Google Cloud Platform (GCP) Vertex AI** cluster.

---

## 5. Scalable Serving: FastAPI + Nginx Load Balancing

At Terralogic, Akhilesh deployed Agentic AI workflows to live customers, leading to a **15% lift in web traffic**. How did the server handle the surge without crashing?

```
User Requests (Thousands per minute)
                |
                v
       [ Nginx Load Balancer ]
       (Reverse Proxy / SSL)
       /          |          \
      v           v           v
[ FastAPI 1 ] [ FastAPI 2 ] [ FastAPI 3 ]  (Docker Containers)
      \           |           /
       +----------+----------+
                  |
                  v
       [ SQLite / Redis State ]
       [ LangGraph AI Agent ]
```

* **FastAPI**: An asynchronous Python web framework built on Starlette and Pydantic, capable of handling thousands of concurrent non-blocking requests.
* **Nginx Load Balancer**: Acts as a traffic director at the front door. If `FastAPI 1` is occupied executing a heavy LangGraph LLM tool call, Nginx immediately routes the next incoming user to `FastAPI 2`.
* **Zero Downtime**: Allows rolling updates where one container is updated at a time without dropping a single active customer session.
