#!/usr/bin/env python3
"""保留原有 fedflow 构建入口。"""
import os
import sys
from pathlib import Path

script = Path(__file__).resolve().parents[2] / "scripts/build_plugin.py"
os.execv(sys.executable, [sys.executable, str(script), "fedflow", *sys.argv[1:]])
