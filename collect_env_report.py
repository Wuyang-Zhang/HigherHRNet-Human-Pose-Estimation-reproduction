#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
env_report.py
跨平台 (Linux + Windows) 环境信息收集
没有信息时写 "未使用"
"""

import os
import platform
import subprocess
import sys
from datetime import datetime

def run_cmd(cmd):
    try:
        return subprocess.check_output(
            cmd, shell=True, stderr=subprocess.STDOUT
        ).decode(errors="ignore").strip()
    except Exception:
        return "未使用"

def safe_import(name):
    try:
        return __import__(name)
    except Exception:
        return None

def read_file(path):
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read().strip()
    except Exception:
        return None

def collect_env():
    report = {}

    # OS & Python
    report["生成时间"] = datetime.now().isoformat()
    report["操作系统"] = f"{platform.system()} {platform.release()} {platform.version()}"
    report["机器架构"] = platform.machine()
    report["Python版本"] = sys.version.split()[0]

    # Conda
    report["Conda环境"] = os.environ.get("CONDA_DEFAULT_ENV", "未使用")
    report["Conda路径"] = os.environ.get("CONDA_PREFIX", "未使用")
    report["Conda版本"] = run_cmd("conda --version")

    # GPU & CUDA
    report["GPU信息"] = run_cmd("nvidia-smi --query-gpu=name,memory.total --format=csv,noheader")
    report["NVIDIA驱动版本"] = run_cmd("nvidia-smi --query-gpu=driver_version --format=csv,noheader")
    report["CUDA版本(nvidia-smi)"] = run_cmd("nvidia-smi --query-gpu=compute_cap --format=csv,noheader")
    report["CUDA版本(nvcc)"] = run_cmd("nvcc --version")

    # 仅 Linux 才尝试读取 /usr/local/cuda/version.txt
    if platform.system() == "Linux":
        cuda_txt = read_file("/usr/local/cuda/version.txt")
        report["CUDA版本(/usr/local/cuda)"] = cuda_txt if cuda_txt else "未使用"
    else:
        report["CUDA版本(/usr/local/cuda)"] = "未使用"

    # PyTorch
    torch = safe_import("torch")
    if torch:
        report["PyTorch版本"] = torch.__version__
        report["PyTorch CUDA版本"] = getattr(torch.version, "cuda", "未使用")
        try:
            cudnn_v = getattr(torch.backends.cudnn, "version", lambda: "未使用")()
            report["cuDNN版本"] = cudnn_v if cudnn_v else "未使用"
        except Exception:
            report["cuDNN版本"] = "未使用"
        report["Torch CUDA可用"] = torch.cuda.is_available()
    else:
        report["PyTorch版本"] = "未使用"
        report["PyTorch CUDA版本"] = "未使用"
        report["cuDNN版本"] = "未使用"
        report["Torch CUDA可用"] = "未使用"

    # TensorRT
    tensorrt = safe_import("tensorrt")
    report["TensorRT版本"] = getattr(tensorrt, "__version__", "未使用") if tensorrt else "未使用"

    # 其他库
    for lib in ["torchvision", "torchaudio", "onnx", "onnxruntime", "cv2", "numpy", "scipy", "pycuda", "PyQt5"]:
        m = safe_import(lib)
        ver = getattr(m, "__version__", None) if m else None
        report[f"{lib}版本"] = ver if ver else "未使用"

    return report

def save_report(report, filename="env_report.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        for k, v in report.items():
            f.write(f"{k}: {v}\n")
    print(f"✓ 环境信息已保存到 {filename}")

if __name__ == "__main__":
    rep = collect_env()
    save_report(rep)
