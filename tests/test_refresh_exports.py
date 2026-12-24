"""Exercise the offline refresh contract using small, local inputs."""

from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

from tools import refresh_exports as refresh


class RefreshTest(unittest.TestCase):
    def test_rejected_export_prevents_inventory_and_site_writes(self):
        error = subprocess.CalledProcessError(1, "export_tables")
        with patch.object(refresh, "run", side_effect=[None, None, None, error]) as run, \
                patch.object(Path, "write_bytes") as write:
            with self.assertRaises(subprocess.CalledProcessError):
                refresh.main()
            run.assert_called_with("export_tables", "--check")
            write.assert_not_called()

    def test_index_counts_are_derived_and_idempotent(self):
        manifest = {"chunk_count": 3, "bibliography_keys": 5}
        tables = {"row_count": 7, "table_count": 2}
        corrections = {"count": 4}
        before = ("99 JSON Lines chunks. 99 citation keys. 99 corrections recorded. "
                  "99 rows across 99 tables. [Register](verification.html): 99 corrections, other.")
        after = refresh.update_counts(before, manifest, tables, corrections)
        self.assertEqual(after, "3 JSON Lines chunks. 5 citation keys. 4 corrections recorded. "
                         "7 rows across 2 tables. [Register](verification.html): 4 corrections, other.")
        self.assertEqual(after, refresh.update_counts(after, manifest, tables, corrections))
        with self.assertRaises(ValueError):
            refresh.update_counts(after + after, manifest, tables, corrections)
