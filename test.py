"""Verify approval, matching, toolbar shortcuts, submenus and persistence."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

from build import build

bundle = build()
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, HOME=tmp, XDG_RUNTIME_DIR=tmp, XDG_DATA_HOME=tmp, XDG_STATE_HOME=tmp)
    config = Path(tmp) / "config.json"
    base = json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv)>1 else dict(
        version=1, instances=[dict(id="rail")], panels=dict(default_root=dict(title="Desktop", buttons=[])))
    rail = base["instances"][0]["id"]
    config.write_text(json.dumps(base))
    daemon = subprocess.Popen(["macro-deckd", "--mock", "--headless", "--config", config], env=env)

    def ctl(*args, fail=False):
        result = subprocess.run(["macro-deckctl", *args], env=env, text=True, capture_output=True, timeout=5)
        assert (result.returncode != 0) == fail, (args, result.stderr)
        return result.stdout

    try:
        for _ in range(100):
            if (Path(tmp) / "macro-deck.sock").exists():
                break
            time.sleep(.02)
        before = config.read_bytes()
        assert "Ctrl+W" in ctl("import-profile", bundle, fail=True)
        assert config.read_bytes() == before
        ctl("import-profile", bundle, "--approve")
        ctl("import-profile", bundle, "--approve", fail=True)
        for app in ("firefox", "org.mozilla.firefox"):
            ctl("mock-focus", app)
            assert json.loads(ctl("state", rail))["stack"] == ["firefox_root"]
        for key, codes in [("bar_close", [29, 17]), ("bar_next", [29, 15]), ("ff_reader", [29, 56, 19])]:
            assert json.loads(ctl("trigger-button", rail, key))["codes"] == codes
        ctl("trigger-button", rail, "ff_tabs")
        assert json.loads(ctl("trigger-button", rail, "tab_new"))["codes"] == [29, 20]
        if len(sys.argv)>1:
            ctl("restore-profile", "@all", "--approve")
            assert json.loads(ctl("state", rail))["stack"][0] == "firefox_root"
        ctl("reload-config")
        assert "firefox_root" in json.loads(config.read_text())["profiles"]
        print("Firefox installation and shortcuts passed")
    finally:
        daemon.terminate()
        daemon.wait(timeout=3)
