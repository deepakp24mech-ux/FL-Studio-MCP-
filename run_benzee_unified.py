"""Single-entry launcher for the unified BENZEE + FL Studio MCP server."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent
UPSTREAM = ROOT / "upstream_flstudio_mcp" / "src"
if str(ROOT) not in sys.path: sys.path.insert(0, str(ROOT))
if str(UPSTREAM) not in sys.path: sys.path.insert(0, str(UPSTREAM))
from fl_studio_mcp.server import main
if __name__ == "__main__":
    main()
