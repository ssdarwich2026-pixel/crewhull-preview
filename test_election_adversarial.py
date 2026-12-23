"""Adversarial regression tests for the election module.

Each case pins a failure mode found in shadow review.
Run: python3 -m unittest test_election_adversarial -v
"""
import hashlib, json, math, pathlib, tempfile, unittest
from unittest import mock

import brick.election as election
from brick.election import (PitchSpec, fit_check, elect, apply_election,
                            render_election_screen, detect_pitch,
                            verify_brick_drive, ElectionError)


def spec(**kw):
    base = dict(ram_gb=16, free_disk_gb=50, os_name="windows",
                arch="x86_64", connected=True)
    base.update(kw)
    return PitchSpec(**base)


def tree_hashes(d):
    return {str(p.relative_to(d)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(pathlib.Path(d).rglob("*")) if p.is_file()}


class RamUnitsClassTests(unittest.TestCase):
    """Regression 1: GiB-reporting real machines must not be greyed."""

    def test_8gb_class_machine_reported_as_7_6(self):
        for ram in (7.5, 7.6, 7.99, 8.0):
            fit = fit_check(spec(ram_gb=ram))
            self.assertTrue(fit["modes"]["thin"]["eligible"], ram)
            self.assertTrue(fit["modes"]["hybrid"]["eligible"], ram)

    def test_below_8gb_class_still_greyed(self):
        fit = fit_check(spec(ram_gb=7.49))
        self.assertFalse(fit["modes"]["thin"]["eligible"])
        self.assertIn("8GB-class", " ".join(fit["modes"]["thin"]["greyed_reasons"]))

    def test_128gb_class_host_reported_as_125(self):
        for ram in (120, 125, 127.99, 128):
            fit = fit_check(spec(ram_gb=ram, brick_drive_present=True,
                                 brick_drive_gb=1000, brick_drive_verified=True))
            self.assertTrue(fit["modes"]["fat"]["eligible"], ram)
            self.assertIn("one teacher", " ".join(fit["modes"]["fat"]["notes"]))

    def test_below_128gb_class_fat_greyed(self):
        fit = fit_check(spec(ram_gb=119.9, brick_drive_present=True,
                             brick_drive_gb=1000, brick_drive_verified=True))
        self.assertFalse(fit["modes"]["fat"]["eligible"])

    def test_256gb_class_host_reported_as_250_both_teachers(self):
        for ram in (240, 250, 255.99, 256):
            fit = fit_check(spec(ram_gb=ram, brick_drive_present=True,
                                 brick_drive_gb=1000, brick_drive_verified=True))
            self.assertTrue(fit["modes"]["fat"]["eligible"], ram)
            self.assertIn("both teachers", " ".join(fit["modes"]["fat"]["notes"]))

    def test_detect_pitch_decimal_gb_this_machine_not_none(self):
        s = detect_pitch(connected=True)
        self.assertGreaterEqual(s.ram_gb, 7.5)  # small machines report ~7.8GiB
        fit = fit_check(s)
        self.assertTrue(fit["modes"]["thin"]["eligible"]
                        or fit["modes"]["hybrid"]["eligible"])


class InvalidSpecTests(unittest.TestCase):
    """Regression 2: NaN/Inf/negative/junk raise plainly, never Fat-eligible."""

    def test_nan_ram_with_drive_never_fat_eligible(self):
        with self.assertRaises(ElectionError):
            spec(ram_gb=math.nan, brick_drive_present=True, brick_drive_gb=1000)

    def test_inf_and_negative_rejected(self):
        for kw in (dict(ram_gb=math.inf), dict(ram_gb=-16), dict(ram_gb=0),
                   dict(free_disk_gb=math.nan), dict(free_disk_gb=-1),
                   dict(brick_drive_gb=math.inf), dict(brick_drive_gb=-5)):
            with self.assertRaises(ElectionError, msg=str(kw)):
                spec(**kw)

    def test_junk_types_rejected(self):
        for kw in (dict(ram_gb="16"), dict(ram_gb=True), dict(ram_gb=None),
                   dict(os_name=None), dict(os_name=123), dict(os_name="  "),
                   dict(arch=None), dict(arch=64), dict(connected="yes"),
                   dict(brick_drive_present=1)):
            with self.assertRaises(ElectionError, msg=str(kw)):
                spec(**kw)

    def test_non_string_choice_raises_election_error(self):
        for choice in (123, 1.5, b"thin", ["thin"], {"mode": "thin"}, True):
            with self.assertRaises(ElectionError, msg=repr(choice)):
                elect(spec(), choice)

    def test_fit_check_rejects_non_spec(self):
        with self.assertRaises(ElectionError):
            fit_check({"ram_gb": 16})


class DriveVerificationTests(unittest.TestCase):
    """Regression 3: internal folder cannot fool Brick detection."""

    def _manifest(self, d, **over):
        data = {"crewhull_brick": True, "label": "CREWHULL-BRICK-1TB"}
        data.update(over)
        (pathlib.Path(d) / "BRICK-MANIFEST.json").write_text(json.dumps(data))

    def test_internal_folder_with_manifest_not_a_brick(self):
        with tempfile.TemporaryDirectory() as td:
            self._manifest(td)
            present, gb = verify_brick_drive(td)  # real removable check
            self.assertFalse(present)
            self.assertEqual(gb, 0.0)
            s = detect_pitch(brick_drive_path=td)
            self.assertFalse(s.brick_drive_present)
            self.assertFalse(s.brick_drive_verified)

    def test_removable_without_manifest_not_a_brick(self):
        with tempfile.TemporaryDirectory() as td:
            present, _ = verify_brick_drive(
                td, removable_checker=lambda dev, mnt: True)
            self.assertFalse(present)

    def test_removable_with_labelled_manifest_is_a_brick(self):
        with tempfile.TemporaryDirectory() as td:
            self._manifest(td)
            present, gb = verify_brick_drive(
                td, removable_checker=lambda dev, mnt: True)
            self.assertTrue(present)
            self.assertGreater(gb, 0)

    def test_wrong_label_or_corrupt_manifest_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            self._manifest(td, label="SOME-OTHER-DRIVE")
            self.assertFalse(verify_brick_drive(
                td, removable_checker=lambda dev, mnt: True)[0])
        with tempfile.TemporaryDirectory() as td:
            (pathlib.Path(td) / "BRICK-MANIFEST.json").write_text("{not json")
            self.assertFalse(verify_brick_drive(
                td, removable_checker=lambda dev, mnt: True)[0])

    def test_caller_asserted_present_without_verified_greys_fat(self):
        # present=True with verified=False (the default) must never
        # make Fat eligible, however big the RAM/drive numbers are.
        fit = fit_check(spec(ram_gb=256, brick_drive_present=True,
                             brick_drive_gb=1000))
        self.assertFalse(fit["modes"]["fat"]["eligible"])
        self.assertIn("drive not verified",
                      " ".join(fit["modes"]["fat"]["greyed_reasons"]))
        with self.assertRaises(ElectionError):
            elect(spec(ram_gb=256, brick_drive_present=True,
                       brick_drive_gb=1000, brick_drive_verified=False), "fat")

    def test_verified_without_present_still_greyed(self):
        fit = fit_check(spec(ram_gb=256, brick_drive_present=False,
                             brick_drive_gb=1000, brick_drive_verified=True))
        self.assertFalse(fit["modes"]["fat"]["eligible"])

    def test_missing_path_never_guessed(self):
        self.assertEqual(verify_brick_drive("/nonexistent/brick-xyz"), (False, 0.0))
        self.assertFalse(detect_pitch().brick_drive_present)


class PreservationRollbackTests(unittest.TestCase):
    """Regression 4: full-tree coverage, no silent overwrite, rollback."""

    def test_edited_sauce_topup_preserved_on_hybrid(self):
        with tempfile.TemporaryDirectory() as td:
            d = pathlib.Path(td)
            (d / "sauce_topup.jsonl").write_text('{"customer": "edited"}\n')
            r = apply_election(d, spec(), "hybrid")
            backup = d / "sauce_topup.jsonl.customer-backup"
            self.assertEqual(backup.read_text(), '{"customer": "edited"}\n')
            self.assertEqual(r["preserved_backups"][0]["original"], "sauce_topup.jsonl")
            self.assertIn("sauce_topup.jsonl", r["preserved_files"])

    def test_edited_drive_files_preserved_on_fat(self):
        with tempfile.TemporaryDirectory() as td:
            d = pathlib.Path(td)
            (d / "drive").mkdir()
            edited = {"drive/fat_sauce_extra.jsonl": "mine\n",
                      "drive/TEACHER-SEAT-STUB.md": "my notes\n",
                      "drive/keep.txt": "untouched\n"}
            for rel, text in edited.items():
                (d / rel).write_text(text)
            fat = spec(ram_gb=256, brick_drive_present=True, brick_drive_gb=1000,
                       brick_drive_verified=True)
            r = apply_election(d, fat, "fat")
            for rel in ("drive/fat_sauce_extra.jsonl", "drive/TEACHER-SEAT-STUB.md"):
                self.assertEqual((d / (rel + ".customer-backup")).read_text(),
                                 edited[rel])
            self.assertEqual((d / "drive/keep.txt").read_text(), "untouched\n")
            self.assertEqual(len(r["preserved_backups"]), 2)

    def test_full_tree_outside_old_globs_preserved(self):
        with tempfile.TemporaryDirectory() as td:
            d = pathlib.Path(td)
            files = {"notes.txt": "a\n", "deep/nested/x.bin": "b\n",
                     "sauce_local.jsonl": "c\n", "answer_cache.jsonl": "d\n"}
            for rel, text in files.items():
                (d / rel).parent.mkdir(parents=True, exist_ok=True)
                (d / rel).write_text(text)
            apply_election(d, spec(), "hybrid")
            for rel, text in files.items():
                self.assertEqual((d / rel).read_text(), text)

    def test_corrupting_switch_rolls_back_exactly(self):
        with tempfile.TemporaryDirectory() as td:
            d = pathlib.Path(td) / "instance"
            d.mkdir()
            (d / "work.txt").write_text("customer work\n")
            (d / "sauce_topup.jsonl").write_text('{"customer": 1}\n')
            apply_election(d, spec(connected=False), "thin")
            before = tree_hashes(d)

            def corrupt(instance_dir):
                p = pathlib.Path(instance_dir)
                (p / "work.txt").write_text("CORRUPTED\n")
                (p / "added-by-switch.txt").write_text("new\n")
                (p / "sauce_topup.jsonl").write_text("overwritten\n")
                from brick.config import write_config
                return {"mode": "hybrid", "config": write_config(p, "hybrid")}

            with mock.patch.object(election, "to_hybrid", corrupt):
                with self.assertRaises(ElectionError) as cm:
                    apply_election(d, spec(), "hybrid")
            self.assertIn("put everything back", str(cm.exception))
            self.assertEqual(tree_hashes(d), before)  # switch not left applied
            self.assertEqual(json.loads((d / "config.json").read_text())["mode"], "thin")

    def test_exploding_switch_rolls_back(self):
        with tempfile.TemporaryDirectory() as td:
            d = pathlib.Path(td) / "instance"
            apply_election(d, spec(connected=False), "thin")
            (d / "keep.txt").write_text("keep\n")
            before = tree_hashes(d)
            with mock.patch.object(election, "to_hybrid",
                                   side_effect=RuntimeError("boom")):
                with self.assertRaises(ElectionError):
                    apply_election(d, spec(), "hybrid")
            self.assertEqual(tree_hashes(d), before)


class ArchAndRobustnessTests(unittest.TestCase):
    """Regression 5: aliases accepted, refusal creates nothing, corrupt config."""

    def test_arch_aliases_accepted(self):
        for os_name, arch in (("macos", "aarch64"), ("windows", "x86-64"),
                              ("linux", "AMD64"), ("Darwin", "aarch64"),
                              (" Mac OS ", "x64"), ("win32", "amd64")):
            fit = fit_check(spec(os_name=os_name, arch=arch))
            self.assertEqual(fit["recommended"], "hybrid", (os_name, arch))

    def test_windows_arm_still_deferred(self):
        fit = fit_check(spec(os_name="windows", arch="arm64"))
        self.assertIsNone(fit["recommended"])

    def test_refused_election_creates_no_instance_dir(self):
        with tempfile.TemporaryDirectory() as td:
            d = pathlib.Path(td) / "new-instance"
            with self.assertRaises(ElectionError):
                apply_election(d, spec(), "fat")  # greyed
            self.assertFalse(d.exists())
            with self.assertRaises(ElectionError):
                apply_election(d, spec(), 123)    # junk choice
            self.assertFalse(d.exists())

    def test_corrupt_config_plain_error_files_untouched(self):
        with tempfile.TemporaryDirectory() as td:
            d = pathlib.Path(td)
            (d / "config.json").write_text("{corrupt")
            (d / "keep.txt").write_text("keep\n")
            before = tree_hashes(d)
            with self.assertRaises(ElectionError) as cm:
                apply_election(d, spec(), "hybrid")
            self.assertIn("damaged", str(cm.exception))
            self.assertEqual(tree_hashes(d), before)

    def test_non_dict_config_plain_error(self):
        with tempfile.TemporaryDirectory() as td:
            d = pathlib.Path(td)
            (d / "config.json").write_text('["hybrid"]')
            with self.assertRaises(ElectionError):
                apply_election(d, spec(), "hybrid")


class ScreenCopyTests(unittest.TestCase):
    """Regression 6: shadow/stub label, honest no-fit copy."""

    def test_screen_carries_shadow_stub_label(self):
        screen = render_election_screen(spec())
        self.assertIn("Shadow test rig", screen)
        self.assertIn("stubs", screen)
        self.assertIn("Not live, not publish-ready", screen)

    def test_no_fit_screen_no_change_your_pick(self):
        screen = render_election_screen(spec(os_name="chromeos", arch="arm64"))
        self.assertIn("Nothing to pick", screen)
        self.assertNotIn("change your pick later", screen)

    def test_normal_screen_still_change_later(self):
        self.assertIn("change your pick later", render_election_screen(spec()))


class BoundaryRegressionTests(unittest.TestCase):
    """Boundary passes that must stay passing."""

    def test_disk_boundaries(self):
        self.assertFalse(fit_check(spec(free_disk_gb=1.99))["modes"]["thin"]["eligible"])
        self.assertTrue(fit_check(spec(free_disk_gb=2.0))["modes"]["thin"]["eligible"])
        self.assertFalse(fit_check(spec(free_disk_gb=4.99))["modes"]["hybrid"]["eligible"])
        self.assertTrue(fit_check(spec(free_disk_gb=5.0))["modes"]["hybrid"]["eligible"])

    def test_drive_boundaries(self):
        for gb, ok in ((899.9, False), (900, True), (931, True)):
            fit = fit_check(spec(ram_gb=256, brick_drive_present=True,
                                 brick_drive_gb=gb, brick_drive_verified=True))
            self.assertEqual(fit["modes"]["fat"]["eligible"], ok, gb)


if __name__ == "__main__":
    unittest.main()
