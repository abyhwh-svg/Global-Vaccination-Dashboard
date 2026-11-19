
from pathlib import Path
import runpy

# Launch the redesigned vaccination dashboard
dashboard_file = Path(__file__).resolve().parent / "dashboard_redesigned.py"

runpy.run_path(str(dashboard_file), run_name="__main__")
