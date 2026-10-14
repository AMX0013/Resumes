# Chapter 1: Computer Vision & 3D Perception
### From 2D Pixels to 3D Physical World Understanding

> **Prerequisite Knowledge**: None. We start with how a computer stores an image and build all the way up to autonomous vehicle multi-task neural networks and 3D camera geometry.

---

## 1. First Principles: How Do Computers "See"?

To a human, an image is a scene with people, cars, or boxes.  
To a computer, an image is just a **grid of numbers (a 2D or 3D tensor)**.

```
An Image (Height x Width x 3 Channels):
       Red Channel         Green Channel        Blue Channel
    [ 255  120   45 ]    [  10   10   20 ]    [ 200  200  210 ]
    [ 180  200   90 ]    [  50   80  100 ]    [  10   15   30 ]
    [   0   25  255 ]    [ 255  240  200 ]    [  80   90  110 ]
```

* Each pixel has values from `0` (completely dark) to `255` (full intensity).
* **The Core Problem of Computer Vision**: How do you look at millions of raw numbers (`[255, 120, 45, ...]`) and conclude: *"There is a cardboard box rotated at 35 degrees sitting 4.2 meters in front of the autonomous forklift"*?

### The Evolution of Vision Tasks

```
+--------------------------------------------------------------------------+
| 1. Classification       | "There is a cat in this image."                |
| 2. 2D Object Detection  | "There is a cat at [x=10, y=20, w=50, h=60]."  |
| 3. Oriented Bounding Box| "There is a cat at [x, y, w, h] tilted at 30°."|
| 4. Semantic Segmentation| "Every pixel colored red belongs to the road." |
| 5. Keypoint / Pose      | "The person's elbow is at (x1, y1), knee at .."|
| 6. 3D Object Detection  | "There is a 3D box at (X, Y, Z) in meters."    |
+--------------------------------------------------------------------------+
```

---

## 2. Oriented Bounding Box (OBB) Detection (Walmart Experience)

### The Business & Engineering Problem
In standard 2D object detection (e.g., standard YOLO), objects are boxed using **Axis-Aligned Bounding Boxes (AABB)**. These are upright rectangles: $(x, y, \text{width}, \text{height})$.

* **The Failure Mode in Retail / Warehouses**:  
  Imagine long, thin retail items (bottles, toothbrushes, cereal boxes) or packages on a conveyor belt. If an item is tilted at a 45-degree angle:
  * An upright rectangle covers the target object **plus** huge amounts of empty background and neighboring items!
  * If two tilted items sit side-by-side, their upright bounding boxes overlap by 60–80%, causing the vision system to mistakenly think they are colliding or miss one due to Non-Maximum Suppression (NMS).

```
Axis-Aligned Bounding Box (AABB):     Oriented Bounding Box (OBB):
+---------------------+                      / \
|      .              |                     /   \
|       .   Package   |                    / Pack\
|        .            |                   /  age  \
|         .           |                   \       /
|          .          |                    \     /
+---------------------+                     \   /
 (Wastes empty space, overlaps neighbors)    \ / (Tight fit with angle θ)
```

### How OBB Works Technically
An Oriented Bounding Box model outputs **5 parameters per object**:
$$\text{Box} = (x_c, y_c, w, h, \theta)$$
Where:
* $(x_c, y_c)$ = center coordinate of the object
* $w, h$ = width and height of the box along its principal axis
* $\theta$ = rotation angle (typically between $-90^\circ$ and $+90^\circ$ or $-\pi$ and $+\pi$)

Akhilesh utilized **Ultralytics (YOLOv8-OBB / YOLOv11-OBB)**. The neural network predicts the angle offset and minimizes an angular loss (such as Probabilistic IoU or Gaussian Wasserstein Distance), which handles the circular boundary problem (e.g., $-90^\circ$ is identical to $+90^\circ$).

### Understanding the 7% Improvement in `mAP50-95`
In his Walmart role, Akhilesh improved `mAP50-95` by **7%**. Why is that significant?

#### What is IoU (Intersection over Union)?
Before calculating accuracy, the computer checks how well the predicted box overlaps with the real human-drawn box (Ground Truth):
$$\text{IoU} = \frac{\text{Area of Overlap}}{\text{Area of Union}}$$

* $\text{IoU} = 1.0$: Absolute perfection.
* $\text{IoU} = 0.5$: Moderate overlap (50% overlapping).
* $\text{IoU} = 0.95$: Extremely tight, razor-sharp fit.

#### What is mAP (Mean Average Precision)?
* **mAP@50**: A prediction counts as "correct" if its overlap $\text{IoU} \ge 0.50$. This is very forgiving. Even sloppy boxes get counted as correct.
* **mAP@50-95**: The model is tested at 10 different thresholds: $\text{IoU} \in [0.50, 0.55, 0.60, \dots, 0.95]$, and the scores are averaged.
  * To get a high `mAP50-95`, the model cannot just guess roughly where the item is; its boundary and angle must be **pixel-precise**.
* **Impact of +7%**: In retail robotics, a 7% gain on `mAP50-95` means the robotic gripper or scanner makes far fewer misalignments, directly preventing warehouse jams and mispicks.

---

## 3. Camera Calibration & 2D-to-3D Projection (Trigent Experience)

In camera feeds, an object is just pixels on a flat screen: $(u, v)$. But a robot or autonomous car needs to know real-world physical coordinates in meters: $(X, Y, Z)$.

```
Pixel Coordinates (2D)               Real-World 3D Space (Meters)
    (u, v) on flat image  ========>    (X, Y, Z) relative to camera or room
```

### The Pinhole Camera Model & Math Breakdown
A camera turns a 3D ray of light into a 2D pixel through two mathematical transformations:

$$\begin{bmatrix} u \\ v \\ 1 \end{bmatrix} = \mathbf{K} \cdot [\mathbf{R} \mid \mathbf{t}] \cdot \begin{bmatrix} X_w \\ Y_w \\ Z_w \\ 1 \end{bmatrix}$$

1. **Extrinsics $[\mathbf{R} \mid \mathbf{t}]$**:
   * Where is the camera located in the room?
   * $\mathbf{R}$ (Rotation, $3 \times 3$ matrix): Which way is the lens tilted?
   * $\mathbf{t}$ (Translation vector, $3 \times 1$): How high is the camera mounted off the floor?
2. **Intrinsics $\mathbf{K}$**:
   * The camera’s internal optical anatomy:
   $$\mathbf{K} = \begin{bmatrix} f_x & 0 & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}$$
   * $f_x, f_y$: Focal lengths in pixel units (how zoomed-in the lens is).
   * $c_x, c_y$: The optical center (principal point) where the lens axis hits the image sensor.

### What Akhilesh Built:
1. **Ground Plane Calibration**: Since cameras cannot perceive true depth from a single 2D image without context, assuming objects move on a flat floor allows computing a **Homography Matrix** ($H$) using OpenCV.
2. **Multi-Camera Triangulation**: By observing the same person or forklift from 2 or more overlapping cameras at different angles, the system mathematically intersects the sight lines to compute the exact $(X, Y, Z)$ location in meters without needing an expensive LiDAR sensor.
3. **Trajectory Interpolation**: When an object was temporarily occluded by a pillar or another vehicle, his system interpolated the trajectory over time using polynomial splines to maintain continuous tracking.

---

## 4. Multi-Task Learning: Detection + Lane Segmentation (Flux Auto)

In autonomous vehicles (Flux Auto worked on autonomous trucks), computers run dozens of neural networks simultaneously:
* Network 1: Detect trucks, cars, pedestrians (Bounding boxes).
* Network 2: Segment lanes, road boundaries, drivable area (Pixel masks).
* Network 3: Estimate depth (Distance to road obstacles).

### The Sequential Architecture Bottleneck
If you run each network one after another:
```
Image ===> [Detection Backbone] ===> [Detection Head] ===> 25 ms
Image ===> [Lane Backbone]      ===> [Lane Head]      ===> 25 ms
Total Time = 50 ms per frame (Only 20 Frames Per Second!)
```
An autonomous truck traveling at 65 mph travels nearly **5 feet in 50 ms**. Running sequential models is too slow and burns excessive GPU wattage.

### Akhilesh's Multi-Task Learning (MTL) Solution
Instead of separate backbones, he consolidated them into a single unified network with a **Shared Feature Backbone**:

```
                       +-------------------> [Detection Head] (BBoxes)
                       |
Image ===> [Shared CNN Backbone] (e.g. ResNet)
                       |
                       +-------------------> [Segmentation Head] (Lanes)
```

* **Why it worked**: Both tasks need to extract edges, textures, colors, and perspective. Sharing the backbone computes the heavy convolutions **once**.
* **Result**: Increased inference speed by **35% FPS** (Frames Per Second) while preserving detection accuracy ($>0.6$ mAP) and lane accuracy ($>0.8$ mIoU).

---

## 5. Temporal Video Modeling: ConvLSTM for Lane Segmentation

Standard neural networks look at each video frame in complete isolation:
* Frame 1: Sees lane line clearly.
* Frame 2: Truck passes a shadow under a bridge; sunlight causes a massive glare. Model fails to see the lane line.
* Frame 3: Glare clears; model sees lane line again.

This causes violent flickering and sudden "loss of lane" warnings.

### How ConvLSTM Solves This
A standard **LSTM (Long Short-Term Memory)** remembers past numbers over time, but it only accepts 1D vectors.  
A **Convolutional LSTM (ConvLSTM)** keeps 2D feature maps in its recurrent state:

```
Frame (t-1)  =====> [ Conv2D + Recurrent Gates ] =====> Hidden Memory H(t-1)
                             |                                |
                             v                                v
Frame (t)    =====> [ Conv2D + Recurrent Gates ] =====> Hidden Memory H(t)
                             |
                             v
                 Predicted Lane Mask (Rock Solid, Zero Flicker)
```

* **The Intuition**: The network uses its memory of where the road was 100 milliseconds ago to predict where the road must be now, even if sunlight or rain temporarily blinds the sensor.
* **Metric Achieved**: **0.8+ mIoU** (Mean Intersection over Union). In segmentation, an IoU above 0.8 means over 80% of the lane pixels perfectly match human road annotations.

---

## 6. Human Pose Estimation & Keypoint Detection (HRNet Project)

* **Goal**: Detect 17 anatomical keypoints on human bodies (nose, left eye, right eye, shoulders, elbows, wrists, hips, knees, ankles).
* **Architecture Used**: **HRNet (High-Resolution Network)**.
* **Why HRNet was a breakthrough**: Traditional networks downsample images into tiny low-resolution maps to understand context, then upsample them back. HRNet maintains **high-resolution representations** in parallel across the entire forward pass, repeatedly fusing multi-resolution features.
* **Outcome**: Achieved **0.77 to 0.9+ mAP** on keypoints. In Chapter 6, we explore how he squeezed this heavy network onto a tiny Raspberry Pi 4!
