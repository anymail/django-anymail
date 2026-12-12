"""Tests for the built source and wheel distributions."""

import subprocess
import sys
import tarfile
import tempfile
import unittest
import zipfile
from email import policy
from email.parser import BytesParser
from pathlib import Path, PurePosixPath

PROJECT_ROOT = Path(__file__).parents[1]


class PackagingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tempdir = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tempdir.cleanup)
        cls.build_dir = Path(tempdir.name)

        cls.sdist_dir = cls.build_dir / "sdist"
        cls.sdist_dir.mkdir()
        cls.run_build("--sdist", "--outdir", str(cls.sdist_dir))
        cls.sdist_path = next(cls.sdist_dir.glob("*.tar.gz"))

        cls.direct_wheel_dir = cls.build_dir / "direct-wheel"
        cls.direct_wheel_dir.mkdir()
        cls.run_build("--wheel", "--outdir", str(cls.direct_wheel_dir))
        cls.direct_wheel_path = next(cls.direct_wheel_dir.glob("*.whl"))

        cls.sdist_source_dir = cls.build_dir / "sdist-source"
        cls.sdist_source_dir.mkdir()
        with tarfile.open(cls.sdist_path, "r:gz") as sdist:
            sdist.extractall(cls.sdist_source_dir)
        cls.sdist_project_dir = next(cls.sdist_source_dir.iterdir())

        cls.sdist_wheel_dir = cls.build_dir / "sdist-wheel"
        cls.sdist_wheel_dir.mkdir()
        cls.run_build(
            "--wheel",
            "--outdir",
            str(cls.sdist_wheel_dir),
            source=cls.sdist_project_dir,
        )
        cls.sdist_wheel_path = next(cls.sdist_wheel_dir.glob("*.whl"))

    @classmethod
    def run_build(cls, *args, source=PROJECT_ROOT):
        subprocess.run(
            [sys.executable, "-m", "build", *args, str(source)],
            check=True,
            cwd=PROJECT_ROOT,
        )

    def test_sdist_contains_readme_and_metadata_hook(self):
        with tarfile.open(self.sdist_path, "r:gz") as sdist:
            paths = {PurePosixPath(member.name) for member in sdist.getmembers()}

        self.assertTrue(any(path.name == "README.rst" for path in paths))
        self.assertTrue(any(path.name == "hatch_build.py" for path in paths))

    def test_custom_readme_in_metadata_only(self):
        for dist, wheel_path in [
            ("sdist", self.sdist_wheel_path),
            ("wheel", self.direct_wheel_path),
        ]:
            with self.subTest(dist=dist):
                with zipfile.ZipFile(wheel_path) as wheel:
                    paths = set(wheel.namelist())
                    self.assertNotIn("README.rst", paths)
                    metadata_path = next(
                        path for path in paths if path.endswith(".dist-info/METADATA")
                    )
                    metadata = BytesParser(policy=policy.default).parsebytes(
                        wheel.read(metadata_path)
                    )

                description = metadata.get_payload()
                version = metadata["Version"]
                self.assertIn(f"tag=v{version}", description)
                self.assertIn(f"branch:v{version}", description)
                self.assertIn(f"https://anymail.dev/en/v{version}/", description)
                self.assertNotIn("BEGIN sponsor-logos", description)
                self.assertNotIn("END sponsor-logos", description)
