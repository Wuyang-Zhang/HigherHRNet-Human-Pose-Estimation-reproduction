# ------------------------------------------------------------------------------
# Copyright (c) Microsoft
# Licensed under the MIT License.
# Written by Bin Xiao (leoxiaobin@gmail.com)
# ------------------------------------------------------------------------------

from __future__ import absolute_import
from __future__ import division
from __future__ import print_function

import os.path as osp
import sys


def add_path(p):
    p = osp.abspath(p)
    if p not in sys.path:
        sys.path.insert(0, p)

# 当前文件夹
this_dir   = osp.dirname(osp.abspath(__file__))
# 仓库根目录
repo_root  = osp.abspath(osp.join(this_dir, '..'))
# lib/
lib_path   = osp.join(repo_root, 'lib')
# CrowdPose 的 PythonAPI（这一层里面应该有 crowdposetools/ 目录）
cp_api_path = osp.join(lib_path, 'CrowdPose', 'crowdpose-api', 'PythonAPI')

# 依次加入搜索路径
add_path(repo_root)
add_path(lib_path)
add_path(cp_api_path)

# 可选：调试打印
# print("[_init_paths] added:", repo_root, lib_path, cp_api_path, sep="\n")