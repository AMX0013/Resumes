# HappyRobot System Design: Enterprise Voice AI Worker Architecture
### Real-Time Full-Duplex Inference Engine & Continuous Retraining MLOps Flywheel

> **System Objectives**:  
> 1. **Conversational Turnaround Latency**: $\le 450\text{ ms}$ Time to First Sound (TTFS) across noisy logistics telephony channels.  
> 2. **Operational Gross Margin**: $\ge 85\%$ (achieved via self-hosted open-weights models rather than third-party SaaS APIs).  
> 3. **Deterministic Business Guardrails**: $100\%$ valid JSON schema tool calls to client Transportation Management Systems (TMS).  
> 4. **Continuous Learning Flywheel**: Automated active learning failure triage and zero-downtime canary deployments on Kubernetes.

---

## 1. High-Level Architecture Overview

The system is decoupled into two independent execution lifecycles:
1. **The Real-Time Inference Engine (Online Service)**: A sub-500ms streaming loop orchestrating Go-based WebRTC/SIP telephony, hardware-accelerated ASR, grammar-constrained LLM reasoning, and clause-level streaming TTS.
2. **The Continuous Retraining & MLOps Pipeline (Offline Batch)**: An automated data flywheel using Dagster, Kubeflow on spot GPUs, Weights & Biases, MLflow, and Kubernetes to continuously adapt models to real-world edge cases.

---

## 2. Production Real-Time Inference Engine (Sub-500ms Loop)

```mermaid
flowchart TD
    %% INPUT
    Caller["Caller / Truck Driver (Cellular Audio / SIP)"]
    
    %% STAGE 1
    subgraph STAGE1["Stage 1: Telephony Ingress & Acoustic VAD (Go / WebRTC)"]
        LiveKit["LiveKit SIP Gateway (Go Service)"]
        JitterBuffer["UDP Jitter Buffer & RTP Depacketizer"]
        VAD["Silero VAD & Acoustic Echo Cancellation (50ms)"]
    end

    %% STAGE 2
    subgraph STAGE2["Stage 2: Streaming ASR (TensorRT)"]
        ASR["Streaming ASR: Faster-Whisper / Conformer"]
        Hotword[("Contextual Hotword Trie<br/>Logistics Entities & Shippers")]
    end

    %% STAGE 3
    subgraph STAGE3["Stage 3: Agentic Reasoning & Tool Calling (vLLM on K8s)"]
        LLM["Agent LLM: Fine-Tuned Llama-3-8B (PagedAttention)"]
        Grammar["Grammar Constraint Engine (Outlines JSON Enforcer)"]
        TMS[("Logistics TMS / ERP Database<br/>PostgreSQL / REST API")]
    end

    %% STAGE 4
    subgraph STAGE4["Stage 4: Streaming Speech Synthesis (ONNX)"]
        TTS["Streaming TTS: Kokoro / StyleTTS2"]
    end

    %% STAGE 5
    subgraph STAGE5["Stage 5: Audio Egress & Playback"]
        AudioOut["LiveKit Audio Streamer & Playback Buffer"]
        CallerEar["Caller Earpiece / Bluetooth Headset"]
    end

    %% STAGE 6 (ASYNC / SIDE)
    subgraph STAGE6["Stage 6: Asynchronous Telemetry & Data Ingestion"]
        Kafka["Kafka Ingestion Buffer"]
        AudioLake[("Raw Audio Lake (AWS S3 / GCS)")]
        Prometheus["Prometheus & Grafana (TTFB, P99 Latency, WER)"]
    end

    %% LINEAR FORWARD PIPELINE
    Caller -->|"1. SIP / RTP Inbound Stream"| LiveKit
    LiveKit -->|"2. Packet Stream"| JitterBuffer
    JitterBuffer -->|"3. Clean PCM Audio Chunks (40ms)"| VAD
    VAD -->|"4. Speech Activity Confirmed"| ASR
    Hotword -.->|"Biased Beam Search"| ASR
    ASR -->|"5. Streaming Text Tokens"| LLM
    LLM <-->|"6. Function Invocation"| Grammar
    Grammar <-->|"7. Validated JSON Queries"| TMS
    LLM -->|"8. Chunked Text Clauses (5-8 tokens)"| TTS
    TTS -->|"9. Synthesized Audio Packets (60ms)"| AudioOut
    AudioOut -->|"10. Outbound Audio Stream"| CallerEar

    %% ASYNC TELEMETRY
    LiveKit -.->|"Async Audio Payload"| Kafka
    LiveKit -.->|"Latency Events"| Prometheus
    Kafka -->|"Archive"| AudioLake
```

### Technical Component Deep Dive (Inference Engine)

#### Stage 1: Ingress & Audio Networking (Go / WebRTC)
* **LiveKit SIP Gateway**: Written in **Go** to leverage lightweight goroutines for managing concurrent SIP/VoIP RTP audio connections with minimal memory footprint.
* **Jitter Buffer & Depacketizer**: Reassembles out-of-order UDP audio packets, decodes G.711 / Opus codecs, and normalizes audio into raw single-channel 16 kHz 16-bit PCM chunks.
* **Silero VAD & Acoustic Echo Cancellation (AEC)**:
  * Runs an ultra-lightweight ONNX voice activity detector (30–50 ms window).
  * Implements hardware-synchronized echo cancellation to subtract the bot's own speaker output from the driver's mic input, preventing the AI from falsely interrupting its own speech.

#### Stage 2: Streaming ASR with Contextual Hotword Injection
* **Faster-Whisper / Conformer**: Deployed on **NVIDIA TensorRT** with FP16 precision, generating partial streaming transcriptions within 120 ms of utterance completion.
* **Contextual Hotword Trie**: During beam search decoding, the engine queries an in-memory prefix trie containing domain-specific logistics entities (shipper names, freight types like *"reefer"*, *"dry van"*, *"lumper fee"*). The trie injects positive logit biases into matching tokens, eliminating Out-of-Vocabulary (OOV) phonetic transcription errors.

#### Stage 3: Agentic Reasoning & Deterministic Tool Calling
* **Fine-Tuned Llama-3-8B on vLLM**:
  * Utilizes **PagedAttention** and **KV-Cache Prefix Caching** to retain common system prompt states across turns without recomputing attention matrices.
  * Achieves Time to First Token (TTFT) $\le 100\text{ ms}$.
* **Grammar-Constrained Decoding (Outlines)**: Enforces finite-state automata (FSM) over the LLM output vocabulary. When the agent invokes an external TMS tool, the logits for all tokens violating the strict Pydantic JSON schema are masked to negative infinity ($-\infty$). This guarantees $100\%$ syntactically valid function calls.

#### Stage 4 & 5: Streaming TTS & Audio Playback
* **Clause-Level Semantic Chunking**: The LLM does not wait to finish its sentence. As soon as a punctuation mark (`,`, `.`, `?`) or 5–8 tokens are generated, the clause is pushed directly to the TTS engine.
* **Kokoro / StyleTTS2 (ONNX)**: Generates high-fidelity 24 kHz speech in 60 ms audio packets, streaming directly back through LiveKit into the caller's earpiece while the LLM continues generating subsequent clauses.

---

## 3. Continuous Retraining & MLOps Lifecycle Pipeline

```mermaid
flowchart TD
    %% DATA COLLECTION & CURATION
    subgraph INGEST_TRIAGE["1. Data Ingestion & Active Learning Triage"]
        S3Source[("Raw Audio Lake (AWS S3 / GCS)")]
        DagsterTriage["Dagster / Prefect Failure Mining Pipeline"]
        HumanReview["Human-in-the-Loop Review Queue (Label Studio)"]
        GoldDataset[("Curated Gold Dataset (Parquet / Arrow Shards)")]
    end

    %% DISTRIBUTED TRAINING
    subgraph DISTRIBUTED_TRAINING["2. Distributed Model Training (Kubeflow on AWS/GCP Spot GPUs)"]
        Orchestrator["Dagster Retraining Trigger"]
        TrainASR["Fine-Tune ASR (Torchaudio Engine Noise Augmentation)"]
        TrainLLM["Fine-Tune LLM (LoRA / QLoRA Tool Calling & Negotiation)"]
        TrainTTS["Acoustic Adaptation (Prosody & Expressiveness)"]
    end

    %% EXPERIMENT TRACKING & GOVERNANCE
    subgraph GOVERNANCE["3. Experiment Tracking & Model Governance"]
        WandB["Weights & Biases (Loss, Gradients, MFU, Hyperparam Sweeps)"]
        EvalHarness["Automated Evaluation & Sliced Testing Harness"]
        MLflowRegistry[("MLflow Model Registry (Staging & Production)")]
    end

    %% CI/CD & DEPLOYMENT
    subgraph DEPLOYMENT["4. CI/CD & Production Serving Rollout"]
        GitHubActions["GitHub Actions CI/CD Pipeline"]
        DockerBuild["Docker Container Build (TensorRT / ONNX Compilation)"]
        K8sCanary["Kubernetes Canary Rollout (AWS EKS / GCP GKE)"]
        ProdCluster["Live Production GPU Serving Cluster"]
    end

    %% DATA FLOW
    S3Source -->|"Scheduled Nightly Scan"| DagsterTriage
    DagsterTriage -->|"Filter: High Entropy / Low ASR Confidence / User Corrections"| HumanReview
    HumanReview -->|"Verified Ground Truth"| GoldDataset
    GoldDataset -->|"Trigger Pipeline"| Orchestrator

    %% TRAINING FLOW
    Orchestrator -->|"Dispatch Task"| TrainASR
    Orchestrator -->|"Dispatch Task"| TrainLLM
    Orchestrator -->|"Dispatch Task"| TrainTTS

    TrainASR -->|"Log Epoch Metrics"| WandB
    TrainLLM -->|"Log Epoch Metrics"| WandB
    TrainTTS -->|"Log Epoch Metrics"| WandB

    TrainASR -->|"ASR Weights"| EvalHarness
    TrainLLM -->|"LLM Weights"| EvalHarness
    TrainTTS -->|"TTS Weights"| EvalHarness

    %% EVALUATION & PROMOTION
    EvalHarness -->|"Gate: WER < 6%, P99 < 180ms, 100% JSON Schema Validity"| MLflowRegistry
    MLflowRegistry -->|"Release Tag: v2.4-prod"| GitHubActions

    %% DEPLOYMENT FLOW
    GitHubActions -->|"Build & Optimize"| DockerBuild
    DockerBuild -->|"Helm Chart Update"| K8sCanary
    K8sCanary -->|"Zero-Downtime Rolling Swap with Connection Draining"| ProdCluster
```

### Technical Component Deep Dive (MLOps Flywheel)

#### Stage 1: Active Learning Failure Mining (Dagster / Prefect)
* Rather than annotating thousands of hours of clean routine calls, **Dagster** runs nightly batch filters to extract the **top 2% most informative failure calls**:
  * Calls where caller interrupted the bot with negative sentiment (*"No"*, *"Wrong"*, *"Stop"*).
  * Calls with early drop-offs ($<30\text{ seconds}$).
  * Calls where average ASR acoustic confidence dropped below $0.70$.
* These high-entropy segments are ingested into **Label Studio** for rapid human annotation and stored in versioned Apache Arrow/Parquet shards.

#### Stage 2: Distributed Training with Synthetic Augmentation (Kubeflow)
* **Compute Layer**: Distributed PyTorch jobs executed on **Kubeflow** using cost-effective Spot GPU instances on AWS/GCP.
* **Audio Augmentation**: Torchaudio dynamically mixes clean speech with background highway rumble, diesel engine reverberation, and narrowband G.711 telephony codecs at randomized signal-to-noise ratios (SNR: 0 dB to 15 dB).
* **LLM Adaptation**: Parameter-Efficient Fine-Tuning (**LoRA / QLoRA**) updates the 8B model on newly negotiated freight rate transcripts and multi-step tool call resolutions.

#### Stage 3: Governance & Sliced Evaluation Gates (W&B + MLflow)
* **Weights & Biases (W&B)**: Tracks live loss curves, GPU memory bandwidth saturation (MFU), learning rate schedules, and hyperparameter sweeps.
* **Automated Evaluation Harness**: Before any model candidate enters the registry, it must pass non-negotiable gates:
  1. Logistics Word Error Rate (WER) $\le 6\%$.
  2. Zero regression on the golden benchmark dataset.
  3. $100\%$ valid JSON syntax on 1,000 synthetic test tool calls.
  4. P99 inference latency $\le 180\text{ ms}$ on target L40S hardware.
* **MLflow Model Registry**: Checkpoints passing all gates are tagged with immutable semantic versions (`v2.4-prod`) and staged for release.

#### Stage 4: CI/CD & Zero-Downtime Canary Rollout (Docker + K8s)
* **GitHub Actions**: Triggers a container build containing the new model weights compiled into optimized TensorRT engines.
* **Kubernetes Canary Rollout**: Routes 5% of incoming calls to the new pod replica set.
* **Graceful Connection Draining**: When rolling pods, active live calls are pinned to existing pods until the conversation naturally terminates, ensuring zero severed phone calls.

---

## 4. End-to-End Latency Budget (Target: $\le 450\text{ ms}$)

| Pipeline Component | Technology | Target Latency | Cumulative Latency |
| :--- | :--- | :--- | :--- |
| **Telephony Ingress & Jitter Buffer** | Go / LiveKit SIP | 30 ms | 30 ms |
| **Voice Activity Detection (VAD)** | Silero VAD (ONNX) | 40 ms | 70 ms |
| **Streaming Speech-to-Text (ASR)** | Faster-Whisper (TensorRT FP16) | 130 ms | 200 ms |
| **LLM Time to First Token (TTFT)** | Llama-3-8B on vLLM (Prefix Cached) | 110 ms | 310 ms |
| **Streaming Text-to-Speech (TTS)** | Kokoro / StyleTTS2 (ONNX Runtime) | 80 ms | 390 ms |
| **Audio Egress & Packetization** | Go WebRTC RTP Streamer | 30 ms | **420 ms (Total TTFS)** |

---

## 5. Technology Stack Summary (Mapping to Role Requirements)

| Domain | Core Industrial Technologies Deployed |
| :--- | :--- |
| **Telephony & Real-Time Ingress** | Go, LiveKit, WebRTC, SIP, G.711, Opus, Silero VAD |
| **Speech Recognition (ASR)** | Faster-Whisper, Conformer, NVIDIA TensorRT, Beam Search with Contextual Hotword Tries |
| **Language Models & Tool Calling**| Fine-Tuned Llama-3-8B, vLLM, PagedAttention, Outlines (Grammar-Constrained Decoding) |
| **Speech Synthesis (TTS)** | Kokoro, StyleTTS2, ONNX Runtime, Chunked Clause-Level Streaming |
| **Data Orchestration** | Dagster, Prefect, Apache Arrow, Parquet, Torchaudio |
| **Distributed Training & Tracking**| Kubeflow on Kubernetes, PyTorch DDP, LoRA/QLoRA, Weights & Biases (W&B) |
| **Model Governance & MLOps** | MLflow Model Registry, Automated Sliced Testing Harness |
| **Cloud & Deployment Infrastructure**| AWS (EKS, S3, EC2 GPU Spot Instances), GCP (GKE, GCS), Docker, Helm, Prometheus, Grafana |
