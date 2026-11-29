"""Root Flask entrypoint exposing `app` from backend/app.py."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

_backend_path = Path(__file__).resolve().parent / "backend" / "app.py"
_spec = spec_from_file_location("backend_flask_app", _backend_path)
if _spec is None or _spec.loader is None:
    raise RuntimeError(f"Could not load Flask backend from {_backend_path}")
_module = module_from_spec(_spec)
_spec.loader.exec_module(_module)
app = _module.app

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050)
