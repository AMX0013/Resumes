# Chapter 6: Embedded Edge ML & Model Optimization
### Deploying Deep Neural Networks onto Low-Power Hardware (Raspberry Pi 4)

> **Prerequisite Knowledge**: None. We start with the physical limits of hardware, why cloud GPUs cannot be everywhere, and how quantization, ONNX, and TFLite allow complex neural networks to run on a \$35 credit-card-sized computer.

---

## 1. The Cloud vs Edge Dilemma

Most modern AI research is developed on massive cloud servers:
* **Cloud AI Server**: NVIDIA A100/H100 GPU, 80 GB of high-speed VRAM, consumes 700 Watts of electricity, costs \$30,000+.
* **Edge Device (Raspberry Pi 4)**: Quad-core ARM CPU, 4 GB shared RAM, consumes 5 Watts (runs on a phone charger), costs \$35.

```
+------------------------------------+------------------------------------+
| Cloud AI Inference                 | Edge AI Inference                  |
+------------------------------------+------------------------------------+
| High latency (Network round-trip)  | Zero latency (Real-time on-device) |
| High recurring cloud server costs  | Zero ongoing cloud bills           |
| Requires constant internet/Wi-Fi   | Works offline in remote areas      |
| Privacy risks (Sends video to web) | Private (Video never leaves device)|
| Unlimited compute power            | Extremely constrained CPU & memory |
+------------------------------------+------------------------------------+
```

In drones, wearable fitness trackers, autonomous retail carts, and robotics, **you cannot rely on the cloud**. The neural network must run directly on the physical machine.

---

## 2. Why You Cannot Just Run PyTorch on a Raspberry Pi

When you train a model in PyTorch (`model.pth`), it is wrapped in heavy Python libraries.
* Python has a Global Interpreter Lock (GIL) and significant memory overhead.
* A standard PyTorch High-Resolution Net (HRNet) model file might be 150 MB and require gigabytes of temporary RAM during inference.
* On a Raspberry Pi, running raw PyTorch might give you **0.5 frames per second** (a stuttering slide show) and cause the processor to overheat.

To make it fast, an MLE uses **Model Optimization Frameworks**: **ONNX** and **TFLite**.

---

## 3. The 3 Optimization Superpowers

```
                    Raw PyTorch Model (150 MB, FP32)
                                 |
           +---------------------+---------------------+
           |                     |                     |
           v                     v                     v
   [ 1. Quantization ]     [ 2. Pruning ]       [ 3. Operator Fusion ]
  (32-bit Float -> INT8) (Snip useless wires)  (Merge Conv+BN+ReLU)
           |                     |                     |
           +---------------------+---------------------+
                                 |
                                 v
               Optimized ONNX / TFLite Model (35 MB, INT8)
                   Runs at 25+ FPS on ARM CPU!
```

### 1. Quantization (From FP32 to INT8)
By default, neural networks store weights as 32-bit floating-point numbers:
$$\text{Weight} = -0.384729184 \dots \quad (4 \text{ bytes per number})$$

* **The Realization**: A neural network doesn't need 9 decimal places of precision to detect an elbow or a retail box.
* **INT8 Quantization**: Maps those continuous floats into simple 8-bit integers from $-128$ to $+127$ (1 byte per number):
  $$\text{Quantized Weight} = \text{round}\left( \frac{\text{Float Weight}}{\text{Scale}} \right) + \text{ZeroPoint}$$
* **Immediate Benefits**:
  * **4x Smaller Model Size**: Drops from 160 MB down to 40 MB.
  * **4x Less Memory Bandwidth**: The CPU doesn't choke waiting for memory to load.
  * **ARM NEON Acceleration**: ARM CPUs have special hardware instructions that multiply four 8-bit integers in a single clock cycle!

### 2. Operator Fusion
In PyTorch, a layer often consists of:
1. `Conv2D` (Convolution)
2. `BatchNorm` (Normalization)
3. `ReLU` (Activation function)

Normally, the CPU reads the data from RAM, computes Convolution, writes back to RAM; reads from RAM, computes BatchNorm, writes back to RAM; reads from RAM, computes ReLU, writes back to RAM.  
**Operator Fusion** mathematically folds BatchNorm and ReLU directly into the Convolution weights, computing all three operations in a single memory pass!

---

## 4. What are ONNX and TFLite?

### ONNX (Open Neural Network Exchange)
* **The Universal Translator**: In the past, if you trained in PyTorch, you could only deploy in PyTorch. ONNX provides a standardized open format (`.onnx`).
* **ONNX Runtime (C++)**: Strips away Python completely. It runs pure, compiled C++ code optimized for specific microprocessors (Intel, AMD, ARM, Apple Silicon).

### TensorFlow Lite (TFLite)
* Google’s dedicated framework for mobile and embedded devices.
* Uses the **FlatBuffers** format, which allows reading the model directly from disk without allocating large chunks of temporary memory (Zero-Copy deserialization).

---

## 5. Akhilesh's Project: HRNet Pose Estimation on Raspberry Pi 4

### The Achievement:
* Trained **HRNet (High-Resolution Network)** in PyTorch to detect 17 human joints (nose, eyes, shoulders, elbows, wrists, knees, ankles) with **0.77 mAP**.
* Exported the network through ONNX and quantized it into TFLite.
* Successfully ran the pose tracker in real-time on a standalone **Raspberry Pi 4**, proving that cutting-edge vision models can run without cloud connectivity on low-cost hardware.
