"""Tests for fit-check + recommendation + election/override + mode switch.
Stdlib unittest, no network.
Run: python3 -m unittest test_election -v
"""
import hashlib, json, pathlib, tempfile, unittest

from brick.election import (PitchSpec, fit_check, elect, apply_election,
                            render_election_screen, detect_pitch, ElectionError)


def spec(**kw):
    base = dict(ram_gb=16, free_disk_gb=50, os_name="windows",
                arch="x86_64", connected=True)
    base.update(kw)
    return PitchSpec(**base)


class FitCheckTests(unittest.TestCase):
    def test_8gb_small_disk_gets_thin_lite(self):
        fit = fit_check(spec(ram_gb=8, free_disk_gb=3))
        self.assertEqual(fit["recommended"], "thin")
        self.assertTrue(fit["lite_only"])
        self.assertTrue(fit["modes"]["thin"]["eligible"])
        self.assertFalse(fit["modes"]["hybrid"]["eligible"])
        self.assertIn("Lite", " ".join(fit["modes"]["hybrid"]["greyed_reasons"]))

    def test_16gb_normal_connected_gets_hybrid(self):
        fit = fit_check(spec())
        self.assertEqual(fit["recommended"], "hybrid")
        self.assertTrue(fit["modes"]["thin"]["eligible"])
        self.assertTrue(fit["modes"]["hybrid"]["eligible"])
        self.assertFalse(fit["modes"]["fat"]["eligible"])

    def test_offline_gets_thin_hybrid_greyed(self):
        fit = fit_check(spec(connected=False))
        self.assertEqual(fit["recommended"], "thin")
        self.assertFalse(fit["modes"]["hybrid"]["eligible"])
        self.assertIn("offline", " ".join(
            fit["modes"]["hybrid"]["greyed_reasons"]).lower())

    def test_fat_eligible_256gb_plus_1tb_drive(self):
        fit = fit_check(spec(ram_gb=256, brick_drive_present=True,
                             brick_drive_gb=1000, brick_drive_verified=True))
        self.assertTrue(fit["modes"]["fat"]["eligible"])
        self.assertIn("both teachers", " ".join(fit["modes"]["fat"]["notes"]))

    def test_fat_eligible_128gb_one_teacher(self):
        fit = fit_check(spec(ram_gb=128, brick_drive_present=True,
                             brick_drive_gb=1000, brick_drive_verified=True))
        self.assertTrue(fit["modes"]["fat"]["eligible"])
        self.assertIn("one teacher", " ".join(fit["modes"]["fat"]["notes"]))

    def test_fat_offline_eligible_recommended(self):
        fit = fit_check(spec(ram_gb=256, connected=False,
                             brick_drive_present=True, brick_drive_gb=1000,
                             brick_drive_verified=True))
        self.assertEqual(fit["recommended"], "fat")

    def test_fat_greyed_no_drive_no_ram_both_reasons(self):
        reasons = " ".join(fit_check(spec())["modes"]["fat"]["greyed_reasons"])
        self.assertIn("No verified 1TB Brick drive", reasons)
        self.assertIn("128GB", reasons)

    def test_fat_greyed_drive_present_ram_too_small(self):
        fit = fit_check(spec(brick_drive_present=True, brick_drive_gb=1000,
                             brick_drive_verified=True))
        reasons = " ".join(fit["modes"]["fat"]["greyed_reasons"])
        self.assertFalse(fit["modes"]["fat"]["eligible"])
        self.assertIn("memory", reasons)
        self.assertNotIn("No verified 1TB Brick drive", reasons)

    def test_fat_greyed_big_ram_no_drive(self):
        fit = fit_check(spec(ram_gb=256))
        reasons = " ".join(fit["modes"]["fat"]["greyed_reasons"])
        self.assertFalse(fit["modes"]["fat"]["eligible"])
        self.assertIn("No verified 1TB Brick drive", reasons)
        self.assertNotIn("big-memory host", reasons)

    def test_fat_greyed_drive_too_small(self):
        fit = fit_check(spec(ram_gb=256, brick_drive_present=True,
                             brick_drive_gb=500, brick_drive_verified=True))
        self.assertFalse(fit["modes"]["fat"]["eligible"])
        self.assertIn("1TB", " ".join(fit["modes"]["fat"]["greyed_reasons"]))

    def test_fat_greyed_drive_present_but_not_verified(self):
        # Trust boundary: caller-asserted presence is not proof.
        fit = fit_check(spec(ram_gb=256, brick_drive_present=True,
                             brick_drive_gb=1000, brick_drive_verified=False))
        self.assertFalse(fit["modes"]["fat"]["eligible"])
        self.assertIn("drive not verified",
                      " ".join(fit["modes"]["fat"]["greyed_reasons"]))
        with self.assertRaises(ElectionError) as cm:
            elect(spec(ram_gb=256, brick_drive_present=True,
                       brick_drive_gb=1000), "fat")
        self.assertIn("drive not verified", str(cm.exception))

    def test_unsupported_os_nothing_eligible(self):
        fit = fit_check(spec(os_name="chromeos", arch="arm64"))
        self.assertIsNone(fit["recommended"])
        for mode in ("thin", "hybrid", "fat"):
            self.assertFalse(fit["modes"][mode]["eligible"])

    def test_disk_under_lite_nothing_eligible(self):
        fit = fit_check(spec(free_disk_gb=1))
        self.assertFalse(fit["modes"]["thin"]["eligible"])
        self.assertFalse(fit["modes"]["hybrid"]["eligible"])

    def test_ram_under_8_greyed(self):
        fit = fit_check(spec(ram_gb=4))
        self.assertFalse(fit["modes"]["thin"]["eligible"])
        self.assertIn("8GB", " ".join(fit["modes"]["thin"]["greyed_reasons"]))

    def test_mac_apple_silicon_and_linux_arm_supported(self):
        self.assertEqual(fit_check(spec(os_name="macos", arch="arm64"))["recommended"], "hybrid")
        self.assertEqual(fit_check(spec(os_name="linux", arch="aarch64"))["recommended"], "hybrid")


class ElectionTests(unittest.TestCase):
    def test_accept_recommendation(self):
        r = elect(spec())
        self.assertEqual(r["elected"], "hybrid")
        self.assertFalse(r["override"])

    def test_override_recommendation(self):
        r = elect(spec(), "thin")   # Hybrid recommended, customer elects Thin
        self.assertEqual(r["elected"], "thin")
        self.assertEqual(r["recommended"], "hybrid")
        self.assertTrue(r["override"])

    def test_elect_greyed_fat_raises_plain_reason(self):
        with self.assertRaises(ElectionError) as cm:
            elect(spec(), "fat")
        self.assertIn("Brick drive", str(cm.exception))

    def test_elect_unknown_mode_raises(self):
        with self.assertRaises(ElectionError):
            elect(spec(), "mega")

    def test_screen_copy_plain_language(self):
        screen = render_election_screen(spec())
        self.assertIn("one licence", screen)
        self.assertIn("recommended for you", screen)
        self.assertIn("[greyed out] Fat", screen)
        self.assertIn("Why not:", screen)
        self.assertIn("change your pick later", screen)
        self.assertIn("cards, memory, and work stay put", screen)


class SwitchPreservationTests(unittest.TestCase):
    def test_thin_hybrid_thin_preserves_sentinel_hashes(self):
        with tempfile.TemporaryDirectory() as td:
            d = pathlib.Path(td)
            (d / "cards").mkdir(); (d / "memory").mkdir(); (d / "work").mkdir()
            files = {
                "sentinel_card.json": '{"card": "sentinel", "keep": true}\n',
                "cards/my-card.json": '{"id": 1}\n',
                "memory/notes.md": "customer memory, do not lose\n",
                "work/draft.txt": "customer work in progress\n",
            }
            for rel, text in files.items():
                (d / rel).write_text(text)
            before = {rel: hashlib.sha256((d / rel).read_bytes()).hexdigest()
                      for rel in files}

            r1 = apply_election(d, spec(connected=False))       # Thin (offline)
            self.assertEqual(r1["elected"], "thin")
            r2 = apply_election(d, spec(), "hybrid")            # upgrade
            self.assertEqual(r2["previous_mode"], "thin")
            r3 = apply_election(d, spec(), "thin")              # downgrade/override
            self.assertEqual(r3["previous_mode"], "hybrid")
            self.assertTrue(r3["override"])

            after = {rel: hashlib.sha256((d / rel).read_bytes()).hexdigest()
                     for rel in files}
            self.assertEqual(before, after)
            for r in (r1, r2, r3):
                self.assertTrue(r["preserved_hashes_match"])
            record = json.loads((d / "election.json").read_text())
            self.assertEqual(record["elected"], "thin")
            self.assertTrue(record["changeable_later"])
            config = json.loads((d / "config.json").read_text())
            self.assertEqual(config["mode"], "thin")

    def test_switch_to_greyed_fat_refused_files_untouched(self):
        with tempfile.TemporaryDirectory() as td:
            d = pathlib.Path(td)
            (d / "sentinel_card.json").write_text("keep\n")
            apply_election(d, spec(), "hybrid")
            with self.assertRaises(ElectionError):
                apply_election(d, spec(), "fat")
            self.assertEqual((d / "sentinel_card.json").read_text(), "keep\n")
            self.assertEqual(json.loads((d / "config.json").read_text())["mode"], "hybrid")


class DetectTests(unittest.TestCase):
    def test_detect_pitch_returns_sane_spec(self):
        s = detect_pitch(connected=True)
        self.assertGreater(s.free_disk_gb, 0)
        self.assertTrue(s.os_name)
        self.assertTrue(s.arch)
        self.assertFalse(s.brick_drive_present)  # never guessed


if __name__ == "__main__":
    unittest.main()
