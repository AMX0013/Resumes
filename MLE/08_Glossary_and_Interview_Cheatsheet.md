# Chapter 8: ML Glossary & Technical Interview Cheat Sheet
### A Definitive Reference for Every Acronym, Metric, and System on the Resume

> **Prerequisite Knowledge**: None. Keep this document open as a quick lookup dictionary whenever you encounter unfamiliar ML terminology or want to prepare for technical interview questions.

---

## 1. Master Machine Learning Glossary

### Computer Vision & Geometry
* **AABB (Axis-Aligned Bounding Box)**: Standard upright rectangular box $(x, y, w, h)$. Simple, but includes excessive empty space when objects are tilted.
* **OBB (Oriented Bounding Box)**: A rotated bounding box $(x, y, w, h, \theta)$ that wraps tightly around tilted items, vital in retail, aerial drones, and warehouse robotics.
* **IoU (Intersection over Union)**: Overlap ratio between the predicted box and the human ground-truth box:
  $$\text{IoU} = \frac{\text{Area of Overlap}}{\text{Area of Union}}$$
* **Precision**: Of all the objects the model claimed were boxes, what percentage actually were? ($\frac{TP}{TP + FP}$). High precision means few false alarms.
* **Recall**: Of all the actual boxes in the image, what percentage did the model find? ($\frac{TP}{TP + FN}$). High recall means few missed items.
* **mAP (Mean Average Precision)**: The overall gold-standard score for object detection combining Precision and Recall across all classes.
  * **mAP@50**: A prediction is counted as correct if $\text{IoU} \ge 0.50$ (moderate precision).
  * **mAP@50-95**: The average score across IoU thresholds from 0.50 to 0.95 in steps of 0.05. Tests whether boxes are razor-sharp.
* **mIoU (Mean Intersection over Union)**: The standard metric for Semantic Segmentation (like lane lines). Measures pixel-level overlap accuracy.
* **Camera Intrinsics ($\mathbf{K}$)**: Optical properties of the camera lens and sensor (focal length $f_x, f_y$ and optical center $c_x, c_y$).
* **Camera Extrinsics ($[\mathbf{R} \mid \mathbf{t}]$)**: Physical location and angle of the camera in the 3D room (Rotation and Translation).
* **Homography**: A $3 \times 3$ mathematical matrix that maps coordinates from one flat plane (e.g., flat warehouse floor) to another (the camera image plane).
* **ConvLSTM**: A neural network layer that performs 2D convolutions (spatial understanding) inside an LSTM memory cell (temporal video understanding across consecutive frames).

---

### Large Language Models & Agentic AI
* **LLM (Large Language Model)**: A multi-billion parameter neural network trained to predict the next word or token in a sequence.
* **RAG (Retrieval-Augmented Generation)**: Architecture that looks up relevant text from a private database and pastes it into the LLM prompt before generating an answer. Prevents hallucinations.
* **Vector Embedding**: A list of numbers (e.g., 1,536 floats) representing the core conceptual meaning of a sentence or image.
* **Cosine Similarity**: Mathematical angle comparison between two vectors. Measures how similar two passages are in meaning regardless of wording.
* **ReAct (Reason + Act)**: A design pattern where an LLM alternates between reasoning about what to do next and executing tools (like SQL queries or web searches).
* **LangGraph**: A state-machine framework for building cyclic, fault-tolerant AI agents with persistent database memory and multi-turn loops.
* **LangSmith**: An observability and debugging platform from LangChain to trace execution time, token count, cost, and errors for every step in an agent workflow.
* **Semantic Caching**: Storing past AI answers indexed by meaning. If a new question has a near-identical meaning to a previous one, returns the cached answer instantly for \$0.

---

### Multimodal Models & Search
* **VLM (Vision-Language Model)**: A model that processes images and text together (e.g., CLIP, GPT-4 Vision, Google Gemini).
* **VLA (Vision-Language-Action Model)**: A multimodal model that takes visual images and language instructions as input and outputs physical motor actions for a robot.
* **Two-Tower Architecture**: A search system with two separate encoders: one for text and one for images. Allows pre-computing embeddings offline for sub-millisecond search.
* **Contrastive Learning**: A self-supervised training technique that pulls matching pairs (image + text) closer together while pushing non-matching pairs farther apart.
* **InfoNCE Loss**: The mathematical loss function powering contrastive learning.
* **Recall@K (e.g., Recall@10)**: The percentage of queries where the true desired product appears in the top $K$ results.

---

### Reinforcement Learning & Robotics
* **MuJoCo**: Multi-Joint dynamics with Contact. A high-performance physics simulation engine used to train robots in virtual worlds.
* **PPO (Proximal Policy Optimization)**: An RL algorithm that updates the robot's control policy while using a mathematical clipping boundary to prevent destabilizing, catastrophic updates.
* **DAPG (Demo Augmented Policy Gradient)**: An imitation-learning method that blends human demonstrations with policy gradient exploration, enabling robots to master complex multi-fingered dexterity.
* **Sparse Reward**: An environment where the agent receives zero reward until the final goal is completely accomplished. Makes random exploration nearly impossible without demonstrations.

---

### Embedded Edge ML & MLOps
* **Edge Device**: A physical computing device outside the cloud datacenter (e.g., Raspberry Pi 4, Jetson Nano, drone processor).
* **Quantization**: Converting 32-bit floating-point weights (FP32) into 8-bit integers (INT8), shrinking model file size by 4x and speeding up CPU inference.
* **ONNX (Open Neural Network Exchange)**: An open-source model format allowing neural networks trained in PyTorch or TensorFlow to run on high-performance C++ runtimes.
* **TFLite**: TensorFlow Lite, Google's lightweight runtime for mobile and embedded devices.
* **MLflow**: An open-source platform to track ML experiment metrics, parameters, code versions, and manage the model lifecycle from staging to production.
* **Docker**: A tool that packages software, operating system dependencies, and GPU drivers into a portable container that runs identically on any computer.

---

## 2. Technical Interview Cheat Sheet (Based on the Resume)

Here is how an engineering manager or interview loop would test Akhilesh's experience, along with the first-principles answers:

### Q1: "Why did you use Oriented Bounding Box (OBB) instead of standard bounding boxes at Walmart?"
* **Answer**: *"Standard axis-aligned bounding boxes (AABB) assume objects are upright. In a retail or warehouse environment, products on shelves or conveyor belts are frequently tilted at arbitrary angles. An upright rectangle around a 45-degree tilted box captures a huge amount of empty background and overlaps heavily with adjacent items, causing Non-Maximum Suppression (NMS) to delete valid detections. OBB outputs an angle parameter $\theta$ alongside center coordinates and dimensions $(x, y, w, h, \theta)$, providing a tight, non-overlapping bounding polygon. This precise localization directly boosted our `mAP50-95` by 7%."*

### Q2: "How did you achieve a 4x cost reduction on your RAG Agent at Terralogic?"
* **Answer**: *"We attacked cost at four structural layers:  
  1. **Intelligent Model Routing**: Instead of sending all queries to expensive flagship models, we used a lightweight classifier (SLM) to resolve 80% of basic informational queries with inexpensive models, reserving the flagship model only for complex multi-step reasoning.  
  2. **Semantic Caching**: Implemented a vector similarity cache that checks incoming queries against previously answered queries. Matches with cosine similarity $>0.96$ were returned immediately with zero LLM API cost.  
  3. **Reranking & Chunk Optimization**: Rather than stuffing 15,000 tokens of raw documentation into the prompt, we retrieved the top 10 chunks and used a lightweight cross-encoder to select the 3 most decisive chunks (1,200 tokens), cutting input token cost by over 70%.  
  4. **Prompt Optimization**: Stripped repetitive boilerplate from system prompts to minimize prompt overhead on every turn."*

### Q3: "Why did you consolidate Object Detection and Lane Segmentation into a Multi-Task Model at Flux Auto?"
* **Answer**: *"In autonomous driving, latency is a critical safety constraint. Running two independent neural networks meant feeding the 1080p camera frame through two separate convolutional backbones sequentially. This resulted in redundant feature computation (both networks need low-level edges, textures, and perspective) and took 50 ms per frame (only 20 FPS). By consolidating both tasks onto a single shared backbone with two lightweight task-specific prediction heads, the shared features were computed once. This reduced latency and boosted overall throughput by 35% FPS, comfortably achieving real-time 30+ FPS operation."*

### Q4: "Why did you need DAPG instead of pure Reinforcement Learning for dexterous hand manipulation in MuJoCo?"
* **Answer**: *"A five-fingered anthropomorphic robotic hand has over 20 continuous degrees of freedom. In an object relocation task with sparse rewards (where the reward is 0 unless the object reaches the target bin), the state-action space is astronomically large. A pure RL agent exploring randomly has essentially zero probability of ever stumbling upon a successful relocation grasp. DAPG (Demo Augmented Policy Gradient) bootstraps the policy using human demonstrations to provide an initial 'warm start' in the state space, then uses policy gradient updates (via PPO) to let the agent explore and exceed human performance. This allowed convergence 50% faster than standard Natural Policy Gradients."*

### Q5: "How did you manage to run HRNet on a Raspberry Pi 4?"
* **Answer**: *"HRNet is computationally intensive because it maintains high-resolution feature branches in parallel rather than downsampling to low resolutions. Running standard PyTorch FP32 on a Raspberry Pi 4 CPU would bottleneck memory bandwidth and yield sub-1 FPS performance. We exported the PyTorch graph to ONNX to eliminate Python runtime overhead, and then applied Post-Training Quantization (PTQ) to convert FP32 weights into INT8. This reduced the memory footprint by 75% and enabled the ARM Cortex-A72 CPU to take advantage of 8-bit NEON SIMD instructions, achieving real-time inference at 0.77 mAP."*
