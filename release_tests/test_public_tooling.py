from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from finauth_audit.release.verify_release import _find_install_python


def test_clean_room_installer_uses_active_environment() -> None:
    python = _find_install_python()
    prefix = subprocess.check_output(
        [python, "-c", "import sys; print(sys.prefix)"],
        text=True,
    ).strip()
    assert Path(prefix) == Path(sys.prefix)
