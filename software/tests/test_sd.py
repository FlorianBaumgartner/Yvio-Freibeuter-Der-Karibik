"""Exercise the SD confirmation without invoking diskutil or touching any media."""
import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from scripts import create_yvio_freibeuter_sd as sd


class ConfirmationTests(unittest.TestCase):
    disk = "/dev/disk999"
    card = dict(Whole=True, Internal=False, Removable=True, TotalSize=4_000_000_000,
                VirtualOrPhysical="Physical", MediaName="Test card")

    def check_abort(self, answer, devices, expected):
        with patch("sys.argv", ["sd", "--disk", self.disk]), \
                patch.object(sd, "validate_source"), \
                patch.object(sd, "disk_info", side_effect=devices), \
                patch.object(sd, "run", side_effect=AssertionError("Unexpected command")), \
                patch("builtins.input", return_value=answer), redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(sd.CardError, expected):
                sd.main()

    def test_missing_or_wrong_confirmation(self):
        for answer in ("", "q", "yes", "/dev/disk998"):
            with self.subTest(answer=answer):
                self.check_abort(answer, [self.card], "Cancelled")

    def test_changed_target(self):
        other = dict(self.card, MediaName="Another card")
        self.check_abort(self.disk, [self.card, other], "Target changed")

    def test_virtual_media(self):
        self.check_abort(self.disk, [dict(self.card, VirtualOrPhysical="Virtual")], "physical media")

    def test_internal_storage(self):
        self.check_abort(self.disk, [dict(self.card, Internal=True)], "Internal storage")

    def test_wrong_size(self):
        self.check_abort(self.disk, [dict(self.card, TotalSize=8_000_000_000)], "Wrong size")
