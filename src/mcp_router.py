"""Re-export of jansetu.mcp_router under official BharatGen Embeddathon src/ layout."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from jansetu.mcp_router import *  # noqa: F401,F403
