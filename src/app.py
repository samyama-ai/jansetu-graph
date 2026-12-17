"""JanSetu-Graph FastAPI & JSON-RPC 2.0 MCP Server entrypoint (delegates to root app.py)."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from app import *  # noqa: F401,F403
