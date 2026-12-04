import sys
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec


# Project root directory
ROOT_DIR = Path(__file__).resolve().parents[1]

# Ensure backend modules can be imported
sys.path.insert(0, str(ROOT_DIR))

# Load the root-level api.py explicitly
backend_path = ROOT_DIR / "api.py"

spec = spec_from_file_location("tradesim_backend", backend_path)

if spec is None or spec.loader is None:
    raise ImportError("Could not load the TradeSim backend.")

backend = module_from_spec(spec)
spec.loader.exec_module(backend)

# Vercel uses this FastAPI application
app = backend.app