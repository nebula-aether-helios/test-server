"""
Streamlit Cloud entrypoint.

Streamlit Cloud expects a Python file at the repo root. This wrapper
sets up paths and then runs the actual app inside K-12-Sales-Toolkit/.
"""

import sys
import os
import importlib.util

_ROOT = os.path.dirname(os.path.abspath(__file__))
_TOOLKIT = os.path.join(_ROOT, "K-12-Sales-Toolkit")
_DEMO = os.path.join(_TOOLKIT, "07_streamlit_demo")
_SRC = os.path.join(_TOOLKIT, "src")

for p in [_DEMO, _TOOLKIT, _SRC]:
    if p not in sys.path:
        sys.path.insert(0, p)

spec = importlib.util.spec_from_file_location("app", os.path.join(_DEMO, "app.py"))
app_module = importlib.util.module_from_spec(spec)
app_module.__file__ = os.path.join(_DEMO, "app.py")
spec.loader.exec_module(app_module)
