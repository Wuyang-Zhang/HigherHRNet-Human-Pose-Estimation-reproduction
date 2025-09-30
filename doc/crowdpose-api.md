 **crowdpose-api 就是 CrowdPose 数据集的官方评测/工具包** （风格和 COCO API 一样）。它提供读注释、加载结果、按 **OKS** 指标算 **关键点 mAP** 等评测功能，并带有用于加速的 Cython 扩展（`_mask`）。

## 它主要做什么

* **读取标注** ：加载 `annotations/*.json`（格式与 COCO 近似，含关键点）。
* **加载你的预测结果** ：从 `results.json` 读回模型输出（每人一组 keypoints、score、image_id 等）。
* **评测** ：用  **OKS** （Object Keypoint Similarity）做匹配与计算  **AP、AP50、AP75** ；CrowdPose 还会按拥挤度（Easy/Medium/Hard）分组给出指标。
* **（可选）掩膜/几何工具** ：`_mask` Cython 扩展用于多边形/掩膜的加速运算（和 COCO 的 pycocotools 类似）。

## 什么时候用

* 训练完模型，需要在 **CrowdPose** 验证/测试集上算  **关键点 AP** 。
* 做结果对比、复现实验或提交排行榜前本地自测。

## 典型用法（和 COCO 很像）

```python
from crowdposetools.coco import COCO
from crowdposetools.cocoeval import COCOeval

ann_file = 'annotations/crowdpose_val.json'   # 官方标注
res_file = 'results/keypoints_val_results.json'  # 你的预测

cocoGt = COCO(ann_file)
cocoDt = cocoGt.loadRes(res_file)

e = COCOeval(cocoGt, cocoDt, iouType='keypoints')  # 用 OKS
e.evaluate()
e.accumulate()
e.summarize()   # 打印 AP、AP50/75、各拥挤度分段指标
```

## 和 pycocotools 的关系

* 结构几乎一样：`coco.COCO`/`cocoeval.COCOeval`。
* 只是 **针对 CrowdPose 的关键点标注与评测细节做了适配** （例如拥挤度分段评估）。
* 同样需要编译一个 Cython 扩展（`_mask`），在 Windows 下要用 MSVC 友好的编译参数 。

## 注意

* 官方仓库里曾有一个提交会导致编译/兼容问题，常见做法是**revert 那个提交**后再安装 。
* Windows 建议用 改过参数的 `setup.py` 编译安装；COCO 部分可以用现成的 `pycocotools-windows`/conda-forge 来省事。

**crowdpose-api 是 CrowdPose 的“评测工具箱”， 像用 COCO 一样加载标注/结果并计算关键点 AP。**
