#!/usr/bin/env python3
"""保留原有 pstack-java 构建入口。"""
import os
import sys
from pathlib import Path

script = Path(__file__).resolve().parents[2] / "scripts/build_plugin.py"
os.execv(sys.executable, [sys.executable, str(script), "pstack-java", *sys.argv[1:]])
