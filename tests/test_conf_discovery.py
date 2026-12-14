"""#3: the config is found next to the project, not next to an installed script."""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import secondop_panel as panel  # noqa: E402


class ConfDiscoveryTest(unittest.TestCase):
    def test_project_folder_wins_over_the_script_folder(self):
        with tempfile.TemporaryDirectory() as project, tempfile.TemporaryDirectory() as script:
            local = os.path.join(project, "panel.json")
            with open(local, "w", encoding="utf-8") as fh:
                fh.write('{"quorum": 2}')
            original = panel.CONF_PATH
            panel.CONF_PATH = os.path.join(script, "panel.json")
            try:
                self.assertEqual(local, panel.resolve_conf_path(cwd=project))
                log = panel.resolve_usage_log(panel.resolve_conf_path(cwd=project))
                self.assertEqual(os.path.join(project, "panel_usage.jsonl"), log)
            finally:
                panel.CONF_PATH = original

    def test_script_folder_is_the_fallback(self):
        with tempfile.TemporaryDirectory() as project, tempfile.TemporaryDirectory() as script:
            original = panel.CONF_PATH
            panel.CONF_PATH = os.path.join(script, "panel.json")
            try:
                self.assertEqual(panel.CONF_PATH, panel.resolve_conf_path(cwd=project))
                self.assertEqual(os.path.join(script, "panel_usage.jsonl"), panel.resolve_usage_log())
            finally:
                panel.CONF_PATH = original


if __name__ == "__main__":
    unittest.main()
