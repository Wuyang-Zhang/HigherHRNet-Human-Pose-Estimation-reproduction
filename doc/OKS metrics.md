
## 关键点评估指标 (OKS)

### 1. 定义公式

![1759200063254](image/OKSmetrics/1759200063254.png)

👉  **OKS = 平均关键点相似度** ，类似于目标检测中的 IoU。

### 2. 评价指标

* **AP(^ {50})** ：在 OKS=0.50 时的平均精度
* **AP(^ {75})** ：在 OKS=0.75 时的平均精度
* **AP** ：在多个阈值 (0.50, 0.55, …, 0.95) 下的平均精度
* **AP(^M)** ：中等目标的 AP
* **AP(^L)** ：大目标的 AP
* **AR** ：在多个阈值下的平均召回率

### 3. 类比：IoU vs OKS

* **IoU (目标检测)** ：衡量预测框与真实框的重叠程度
* **OKS (关键点检测)** ：衡量预测关键点与真实关键点的接近程度

### 4. 示例代码 (Python)

```python
import numpy as np

def compute_oks(pred_kpts, gt_kpts, vis, scale, k):
    oks = 0
    valid = 0
    for i in range(len(gt_kpts)):
        if vis[i] > 0:  # 只考虑可见点
            d = np.linalg.norm(pred_kpts[i] - gt_kpts[i])
            oks += np.exp(-d**2 / (2 * (scale**2) * (k[i]**2)))
            valid += 1
    return oks / valid if valid > 0 else 0

# 示例输入
pred = np.array([[10, 10], [20, 20]])
gt   = np.array([[12, 10], [21, 19]])
vis  = [1, 1]  # 都可见
scale = 50
k = [0.1, 0.1]

print("OKS =", compute_oks(pred, gt, vis, scale, k))
```
