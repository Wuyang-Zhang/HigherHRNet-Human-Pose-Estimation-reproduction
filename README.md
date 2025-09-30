# [HigherHRNet: Scale-Aware Representation Learning for Bottom-Up Human Pose Estimation (CVPR 2020)](https://arxiv.org/abs/1908.10357)

## News

* \[2021/04/12\] Welcome to check out our recent work on bottom-up pose estimation (CVPR 2021) [HRNet-DEKR](https://github.com/HRNet/DEKR)!
* \[2020/07/05\] [A very nice blog](https://towardsdatascience.com/overview-of-human-pose-estimation-neural-networks-hrnet-higherhrnet-architectures-and-faq-1954b2f8b249) from Towards Data Science introducing HRNet and HigherHRNet for human pose estimation.
* \[2020/03/12\] Support train/test on the CrowdPose dataset.
* \[2020/02/24\] HigherHRNet is accepted to CVPR2020!
* \[2019/11/23\] Code and models for [HigherHRNet](https://arxiv.org/abs/1908.10357) are now released!
* \[2019/08/27\] HigherHRNet is now on [ArXiv](https://arxiv.org/abs/1908.10357). We will also release code and models, stay tuned!

## Introduction

This is the official code of [HigherHRNet: Scale-Aware Representation Learning for Bottom-Up Human Pose Estimation](https://arxiv.org/abs/1908.10357).
Bottom-up human pose estimation methods have difficulties in predicting the correct pose for small persons due to challenges in scale variation. In this paper, we present **HigherHRNet**: a novel bottom-up human pose estimation method for learning scale-aware representations using high-resolution feature pyramids. Equipped with multi-resolution supervision for training and multi-resolution aggregation  for inference, the proposed approach is able to solve the scale variation challenge in *bottom-up multi-person* pose estimation and localize keypoints more precisely, especially for small person. The feature pyramid in HigherHRNet consists of feature map outputs from HRNet and upsampled higher-resolution outputs through a transposed convolution. HigherHRNet outperforms the previous best bottom-up method by 2.5% AP for medium person on COCO test-dev, showing its effectiveness in handling scale variation. Furthermore, HigherHRNet achieves new state-of-the-art result on COCO test-dev (70.5% AP) without using refinement or other post-processing techniques, surpassing all existing bottom-up methods. HigherHRNet even surpasses all top-down methods on CrowdPose test (67.6% AP), suggesting its robustness in crowded scene.

![Illustrating the architecture of the proposed Higher-HRNet](/figures/arch_v2.png)

## Main Results

### Results on COCO val2017 without multi-scale test

| Method      | Backbone  | Input size | #Params | GFLOPs | AP   | Ap .5 | AP .75 | AP (M) | AP (L) |
| ----------- | --------- | ---------- | ------- | ------ | ---- | ----- | ------ | ------ | ------ |
| HigherHRNet | HRNet-w32 | 512        | 28.6M   | 47.9   | 67.1 | 86.2  | 73.0   | 61.5   | 76.1   |
| HigherHRNet | HRNet-w32 | 640        | 28.6M   | 74.8   | 68.5 | 87.1  | 74.7   | 64.3   | 75.3   |
| HigherHRNet | HRNet-w48 | 640        | 63.8M   | 154.3  | 69.9 | 87.2  | 76.1   | 65.4   | 76.4   |

### Results on COCO val2017 *with* multi-scale test

| Method      | Backbone  | Input size | #Params | GFLOPs | AP   | Ap .5 | AP .75 | AP (M) | AP (L) |
| ----------- | --------- | ---------- | ------- | ------ | ---- | ----- | ------ | ------ | ------ |
| HigherHRNet | HRNet-w32 | 512        | 28.6M   | 47.9   | 69.9 | 87.1  | 76.0   | 65.3   | 77.0   |
| HigherHRNet | HRNet-w32 | 640        | 28.6M   | 74.8   | 70.6 | 88.1  | 76.9   | 66.6   | 76.5   |
| HigherHRNet | HRNet-w48 | 640        | 63.8M   | 154.3  | 72.1 | 88.4  | 78.2   | 67.8   | 78.3   |

### Results on COCO test-dev2017 without multi-scale test

| Method                | Backbone   | Input size | #Params | GFLOPs | AP             | Ap .5          | AP .75         | AP (M)         | AP (L)         |
| --------------------- | ---------- | ---------- | ------- | ------ | -------------- | -------------- | -------------- | -------------- | -------------- |
| OpenPose\*            | -          | -          | -       | -      | 61.8           | 84.9           | 67.5           | 57.1           | 68.2           |
| Hourglass             | Hourglass  | 512        | 277.8M  | 206.9  | 56.6           | 81.8           | 61.8           | 49.8           | 67.0           |
| PersonLab             | ResNet-152 | 1401       | 68.7M   | 405.5  | 66.5           | 88.0           | 72.6           | 62.4           | 72.3           |
| PifPaf                | -          | -          | -       | -      | 66.7           | -              | -              | 62.4           | 72.9           |
| Bottom-up HRNet       | HRNet-w32  | 512        | 28.5M   | 38.9   | 64.1           | 86.3           | 70.4           | 57.4           | 73.9           |
| **HigherHRNet** | HRNet-w32  | 512        | 28.6M   | 47.9   | 66.4           | 87.5           | 72.8           | 61.2           | 74.2           |
| **HigherHRNet** | HRNet-w48  | 640        | 63.8M   | 154.3  | **68.4** | **88.2** | **75.1** | **64.4** | **74.2** |

### Results on COCO test-dev2017 *with* multi-scale test

| Method                | Backbone   | Input size | #Params | GFLOPs | AP             | Ap .5          | AP .75         | AP (M)         | AP (L)         |
| --------------------- | ---------- | ---------- | ------- | ------ | -------------- | -------------- | -------------- | -------------- | -------------- |
| Hourglass             | Hourglass  | 512        | 277.8M  | 206.9  | 63.0           | 85.7           | 68.9           | 58.0           | 70.4           |
| Hourglass\*           | Hourglass  | 512        | 277.8M  | 206.9  | 65.5           | 86.8           | 72.3           | 60.6           | 72.6           |
| PersonLab             | ResNet-152 | 1401       | 68.7M   | 405.5  | 68.7           | 89.0           | 75.4           | 64.1           | 75.5           |
| **HigherHRNet** | HRNet-w48  | 640        | 63.8M   | 154.3  | **70.5** | **89.3** | **77.2** | **66.6** | **75.8** |

### Results on CrowdPose test

| Method                 | AP             | Ap .5          | AP .75         | AP (E)         | AP (M)         | AP (H)         |
| ---------------------- | -------------- | -------------- | -------------- | -------------- | -------------- | -------------- |
| Mask-RCNN              | 57.2           | 83.5           | 60.3           | 69.4           | 57.9           | 45.8           |
| AlphaPose              | 61.0           | 81.3           | 66.0           | 71.2           | 61.4           | 51.1           |
| SPPE                   | 66.0.          | 84.2           | 71.5           | 75.5           | 66.3           | 57.4           |
| OpenPose               | -              | -              | -              | 62.7           | 48.7           | 32.3           |
| **HigherHRNet**  | 65.9           | 86.4           | 70.6           | 73.3           | 66.5           | 57.9           |
| **HigherHRNet+** | **67.6** | **87.4** | **72.6** | **75.8** | **68.1** | **58.9** |

*Note: + indicates using multi-scale test.*

## Environment

The code is developed using python 3.6 on Ubuntu 16.04. NVIDIA GPUs are needed. The code is developed and tested using 4 NVIDIA P100 GPU cards. Other platforms or GPU cards are not fully tested.

## Quick start

### Installation

1. Install pytorch >= v1.1.0 following [official instruction](https://pytorch.org/).

   - **Tested with pytorch v1.4.0**

     [cuda 10.1](https://developer.nvidia.com/cuda-10.1-download-archive-base?target_os=Windows&target_arch=x86_64&target_version=10&target_type=exenetwork);

     [pytorch](https://pytorch.org/get-started/previous-versions/);

   PyTorch 1.4 / torchvision 0.5 only support Python 3.5–3.7, not 3.8+.

   ```
   conda create -n HRnet37 python==3.7 -y
   conda activate HRnet37
   ```
2. Clone this repo, and we'll call the directory that you cloned as ${POSE_ROOT}.
3. Install dependencies:
   Note: Make sure you have installed the corresponding version of cuda. Avoid using cuda during installation and do not use a network proxy.

   Domestic mirrors have removed old packages; even if you specify -c pytorch , the older mirror takes precedence, causing it to be unavailable.Older versions of conda packages on Windows are indeed difficult to find.

   `ERROR: No matching distribution found for torch==1.4.0+cu101`;The official pip repository doesn't have a wheel for torch==1.4.0+cu101. As you can see from the list, 1.4.0 only has: 1.4.0 (generic tag), 1.4.0+cpu, 1.4.0+cu92. Wheels with +cu101 are only available since 1.5.0.

   Stick to PyTorch 1.4/torchvision 0.5 (GPU) and use the cu92 wheel.

   The driver is backwards compatible; you don't need to install CUDA 9.2; a newer NVIDIA driver will suffice. The program can still run because the driver is backward compatible and can "simulate" the operating environment of older versions of CUDA.

   New drivers (supporting CUDA 12) can generally run +cu101/+cu111 wheels.

   ```
   pip install -r requirements.txt
   # conda install pytorch==1.4.0 torchvision==0.5.0 cudatoolkit=10.1 -c pytorch
   pip install --no-cache-dir torch==1.4.0+cu92 torchvision==0.5.0+cu92 -f https://download.pytorch.org/whl/torch_stable.html
   ```
4. Install [COCOAPI](https://github.com/cocodataset/cocoapi):

   ```
   # COCOAPI=/path/to/clone/cocoapi
   git clone https://github.com/cocodataset/cocoapi.git $COCOAPI
   cd $COCOAPI/PythonAPI
   # Install into global site-packages
   make install
   # Alternatively, if you do not have permissions or prefer
   # not to install the COCO API into global site-packages
   python3 setup.py install --user
   ```

   Note that instructions like # COCOAPI=/path/to/install/cocoapi indicate that you should pick a path where you'd like to have the software cloned and then set an environment variable (COCOAPI in this case) accordingly.

   FOR win:

   Install the compiled wheels directly

   ```
   pip install pycocotools-windows
   ```
5. Install [CrowdPoseAPI](https://github.com/Jeff-sjtu/CrowdPose) exactly the same as COCOAPI.

   There is a bug in the CrowdPoseAPI, please reverse `https://github.com/Jeff-sjtu/CrowdPose/commit/785e70d269a554b2ba29daf137354103221f479e`

```
git clone https://github.com/Jeff-sjtu/CrowdPose.git
cd CrowdPose\crowdpose-api\PythonAPI

git revert 785e70d269a554b2ba29daf137354103221f479e --no-edit
# Auto-merging crowdpose-api/PythonAPI/crowdposetools/cocoeval.py
# On branch master
# Your branch is up to date with 'origin/master'.
# nothing to commit, working tree clean
#----------------------------------------
# This “reverting” didn't produce any changes—either the commit had already been rolled back/merged, or the current code was already consistent with the "reverted state." So Git has nothing to commit.
# You can skip this step and compile and install directly
#--------------verify---------------------------
# $ grep -n "stats\[8\]" crowdpose-# api/PythonAPI/crowdposetools/cocoeval.py
# grep -n "stats\[9\]" crowdpose-api/PythonAPI/crowdposetools/cocoeval.py
# grep -n "stats\[10\]" crowdpose-api/PythonAPI/crowdposetools/cocoeval.py
# 522:            stats[8] = _summarize(0, maxDets=self.params.maxDets[2])
# 542:            stats[8] = _summarize(-1, maxDets=20,
# 523:            stats[9] = _summarize(0, areaRng='small',
# 544:            stats[9] = _summarize(-1, maxDets=20,
# 525:            stats[10] = _summarize(0, areaRng='medium',
# 546:            stats[10]=_summarize(-1, maxDets=20,
# If you see = _summarize(1, ... →Description: Not rolled back yet (still 1).
# If you see = _summarize(-1, ... → Description Rolled back 。
#------------------------------------------
pip install -U pip setuptools wheel cython numpy
python setup.py build_ext --inplace
pip install -e .
```

```bash
conda init powershell
# No action taken.

# powershell
# C:\Users\Administrator\Documents\WindowsPowerShell\profile.ps1，# Because running scripts is prohibited on this system. For more information, see the following:
# PowerShell's execution policy blocks scripts (including your profile.ps1 file).


Get-ExecutionPolicy -List Scope   
# Scope ExecutionPolicy
#         ----- ---------------
# MachinePolicy       Undefined
#    UserPolicy       Undefined
#       Process       Undefined
#   CurrentUser       Undefined
#  LocalMachine       Undefined
# All scopes are Undefined, which is equivalent to Default = Restricted (disable running scripts)

# Only extend it to RemoteSigned for the current user (local scripts can run, downloaded scripts must be signed or unblocked)
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
Get-ExecutionPolicy -List      # Looking at the current policy you should see
# CurrentUser=RemoteSigned
#        Scope ExecutionPolicy
#        ----- ---------------
#MachinePolicy       Undefined
#   UserPolicy       Undefined
#      Process       Undefined
#  CurrentUser    RemoteSigned
# LocalMachine       Undefined
conda init powershell
# (base) PS C:\Users\Administrator>
```

Init output(training model output directory) and log(tensorboard log directory) directory:

```
mkdir output 
mkdir log
```

Your directory tree should look like this:

```
${POSE_ROOT}
├── data
├── experiments
├── lib
├── log
├── models
├── output
├── tools 
├── README.md
└── requirements.txt
```

1. Download pretrained models from our model zoo([GoogleDrive](https://drive.google.com/open?id=1bdXVmYrSynPLSk5lptvgyQ8fhziobD50) or [OneDrive](https://1drv.ms/f/s!AhIXJn_J-blW4AwKRMklXVzndJT0))

   ```
   ${POSE_ROOT}
    `-- models
        `-- pytorch
            |-- imagenet
            |   `-- hrnet_w32-36af842e.pth
            `-- pose_coco
                `-- pose_higher_hrnet_w32_512.pth

   ```

### Data preparation

**For COCO data**, please download from [COCO download](http://cocodataset.org/#download), 2017 Train/Val is needed for COCO keypoints training and validation.
Download and extract them under {POSE_ROOT}/data, and make them look like this:

```
${POSE_ROOT}
|-- data
`-- |-- coco
    `-- |-- annotations
        |   |-- person_keypoints_train2017.json
        |   `-- person_keypoints_val2017.json
        `-- images
            |-- train2017
            |   |-- 000000000009.jpg
            |   |-- 000000000025.jpg
            |   |-- 000000000030.jpg
            |   |-- ... 
            `-- val2017
                |-- 000000000139.jpg
                |-- 000000000285.jpg
                |-- 000000000632.jpg
                |-- ... 
```

**For CrowdPose data**, please download from [CrowdPose download](https://github.com/Jeff-sjtu/CrowdPose#dataset), Train/Val is needed for CrowdPose keypoints training and validation.
Download and extract them under {POSE_ROOT}/data, and make them look like this:

```
${POSE_ROOT}
|-- data
`-- |-- crowd_pose
    `-- |-- json
        |   |-- crowdpose_train.json
        |   |-- crowdpose_val.json
        |   |-- crowdpose_trainval.json (generated by tools/crowdpose_concat_train_val.py)
        |   `-- crowdpose_test.json
        `-- images
            |-- 100000.jpg
            |-- 100001.jpg
            |-- 100002.jpg
            |-- 100003.jpg
            |-- 100004.jpg
            |-- 100005.jpg
            |-- ... 
```

After downloading data, run `python tools/crowdpose_concat_train_val.py` under `${POSE_ROOT}` to create trainval set.

Since the coco dataset file is too large, testing and verification are very troublesome. Therefore, you can use `data\split_coco_kpts.py` to reduce the dataset and rename it after obtaining it.Divide person_keypoints_val2017.json into 10 parts, 4 of which are used for training and 1 for verification

Both **COCO Keypoints** and **CrowdPose** are multi-person pose datasets, but they target different scenarios—COCO is large and general with relatively low crowding, while CrowdPose focuses on **crowded/occluded** scenes, with a more uniformly distributed crowd level and a different keypoint definition.

#### Main differences

- **Number of keypoints**
  - COCO: **17** keypoints per person (standard COCO person keypoints).
  - CrowdPose: **14** keypoints per person (re-annotated with a unified scheme).
- **Dataset scale and splits**
  - COCO Keypoints: Train has roughly **~150k** person instances; test has **~80k** (based on the COCO 2017 person keypoints subset).
  - CrowdPose: **20k images / 80k persons**; official splits are **train 10k / val 2k / test 8k**. In your README, you also generate a **trainval** set via a script.
- **Scene characteristics (crowding/occlusion)**
  - COCO: Mostly **non-crowded** scenarios; crowd levels are generally low.
  - CrowdPose: Introduces a **Crowd Index** and **uniformly covers 0–1** crowding levels, emphasizing multi-person overlap and occlusion. Results are additionally reported for **easy / medium / hard** subsets (based on the Crowd Index).
- **Evaluation metrics**
  - Both use **AP/AR under OKS** (e.g., mAP @ 0.50:0.95). CrowdPose also reports by crowding difficulty (easy/medium/hard).
- **Directory layout and annotation filenames**
  - COCO:
    - Annotations: `annotations/person_keypoints_train2017.json`, `person_keypoints_val2017.json`
    - Images: `images/train2017`, `images/val2017`
  - CrowdPose:
    - Annotations: `json/crowdpose_train.json`, `crowdpose_val.json`, `crowdpose_test.json`, and a generated `crowdpose_trainval.json` (created by `tools/crowdpose_concat_train_val.py`)
    - Images placed directly under `images/`

#### When to use which?

- For **general** multi-person pose estimation or benchmarking with mainstream work: start with **COCO Keypoints** (baseline, pretraining).
- For robustness in **crowded/occluded** conditions and grouping challenges: use **CrowdPose** for supplementary evaluation or fine-tuning.

### Training and Testing

#### Testing on COCO val2017 dataset using model zoo's models ([GoogleDrive](https://drive.google.com/drive/folders/1X9-TzWpwbX2zQf2To8lB-ZQHMYviYYh6?usp=sharing))

For single-scale testing:

```
python tools/valid.py  --cfg experiments/coco/higher_hrnet/w32_512_adam_lr1e-3.yaml   TEST.MODEL_FILE models/pytorch/pose_coco/pose_higher_hrnet_w32_512.pth
```

Adapt to different environments：

```
# To solve the problem ：ModuleNotFoundError: No module named 'lib'
$env:PYTHONPATH = (Get-Location).Path + ";" + (Get-Location).Path + "\lib"
python tools/valid.py --cfg experiments/coco/higher_hrnet/w32_512_adam_lr1e-3.yaml TEST.MODEL_FILE models/pytorch/pose_coco/pose_higher_hrnet_w32_512.pth

```

You may encounter this problem ：`ModuleNotFoundError: No module named 'crowdposetools'` .
 The Python module search path (`sys.path`) does not include the directory where your compiled `crowdposetools` lives (typically `lib/CrowdPose/crowdpose-api/PythonAPI/`).
 **Fix:** Add that directory to `sys.path` in `tools/_init_paths.py`, and make sure every script **imports `_init_paths` as the very first line**. Otherwise, subsequent `import crowdposetools` will still fail.
 **Note:** The compiled `.pyd/.so` must match your Python version (e.g., `*_cp37*.pyd` requires Python 3.7). Alternatively, run `pip install -e lib/CrowdPose/crowdpose-api/PythonAPI` to install the package in editable mode and avoid manual path edits.

Minimal `_init_paths.py` snippet:

```python
# tools/_init_paths.py
import os.path as osp, sys

def _add(p):
    p = osp.abspath(p)
    if p not in sys.path:
        sys.path.insert(0, p)

_this = osp.dirname(osp.abspath(__file__))
_root = osp.abspath(osp.join(_this, '..'))
_add(_root)                                     # project root
_add(osp.join(_root, 'lib'))                    # lib/
_add(osp.join(_root, 'lib','CrowdPose','crowdpose-api','PythonAPI'))  # crowdposetools layer
```

In your scripts (put this at the very top):

```python
import _init_paths
import crowdposetools  # will import successfully
```

By default, we use horizontal flip. To test without flip:

```
python tools/valid.py \
    --cfg experiments/coco/higher_hrnet/w32_512_adam_lr1e-3.yaml \
    TEST.MODEL_FILE models/pytorch/pose_coco/pose_higher_hrnet_w32_512.pth \
    TEST.FLIP_TEST False
```

Multi-scale testing is also supported, although we do not report results in our paper:

```
python tools/valid.py \
    --cfg experiments/coco/higher_hrnet/w32_512_adam_lr1e-3.yaml \
    TEST.MODEL_FILE models/pytorch/pose_coco/pose_higher_hrnet_w32_512.pth \
    TEST.SCALE_FACTOR '[0.5, 1.0, 2.0]'
```

#### Training on COCO train2017 dataset

```
python tools/dist_train.py \
    --cfg experiments/coco/higher_hrnet/w32_512_adam_lr1e-3.yaml 
```

By default, it will use all available GPUs on the machine for training. To specify GPUs, use

```
CUDA_VISIBLE_DEVICES=0,1 python tools/dist_train.py \
    --cfg experiments/coco/higher_hrnet/w32_512_adam_lr1e-3.yaml 
```

#### Mixed-precision training

Due to large input size for bottom-up methods, we use mixed-precision training to train our Higher-HRNet by using the following command:

```
python tools/dist_train.py \
    --cfg experiments/coco/higher_hrnet/w32_512_adam_lr1e-3.yaml \
    FP16.ENABLED True FP16.DYNAMIC_LOSS_SCALE True
```

#### Synchronized BatchNorm training

If you have limited GPU memory, please try to reduce batch size and use SyncBN to train our Higher-HRNet by using the following command:

```
python tools/dist_train.py \
    --cfg experiments/coco/higher_hrnet/w32_512_adam_lr1e-3.yaml \
    FP16.ENABLED True FP16.DYNAMIC_LOSS_SCALE True \
    MODEL.SYNC_BN True
```

Our code for mixed-precision training is borrowed from [NVIDIA Apex API](https://github.com/NVIDIA/apex).

#### Training on CrowdPose trainval dataset

```
python tools/dist_train.py \
    --cfg experiments/crowd_pose/higher_hrnet/w32_512_adam_lr1e-3.yaml 
```

### Other applications

Many other dense prediction tasks, such as segmentation, face alignment and object detection, etc. have been benefited by HRNet. More information can be found at [Deep High-Resolution Representation Learning](https://jingdongwang2017.github.io/Projects/HRNet/).

### Other implementations

[mmpose](https://github.com/open-mmlab/mmpose)

## Citation

If you find this work or code is helpful in your research, please cite:

````
@inproceedings{cheng2020bottom,
  title={HigherHRNet: Scale-Aware Representation Learning for Bottom-Up Human Pose Estimation},
  author={Bowen Cheng and Bin Xiao and Jingdong Wang and Honghui Shi and Thomas S. Huang and Lei Zhang},
  booktitle={CVPR},
  year={2020}
}

@inproceedings{SunXLW19,
  title={Deep High-Resolution Representation Learning for Human Pose Estimation},
  author={Ke Sun and Bin Xiao and Dong Liu and Jingdong Wang},
  booktitle={CVPR},
  year={2019}
}

@article{wang2019deep,
  title={Deep High-Resolution Representation Learning for Visual Recognition},
  author={Wang, Jingdong and Sun, Ke and Cheng, Tianheng and Jiang, Borui and Deng, Chaorui and Zhao, Yang and Liu, Dong and Mu, Yadong and Tan, Mingkui and Wang, Xinggang and Liu, Wenyu and Xiao, Bin},
  journal={TPAMI},
  year={2019}
}
````
