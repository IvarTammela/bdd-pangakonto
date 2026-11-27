"""behave'i häälestus: teeb src/ kausta imporditavaks ja annab igale stsenaariumile puhta oleku."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))


def before_scenario(context, scenario):
    context.account = None
    context.error = None
    context.message = None
