#!/usr/bin/env python3
"""Proves bare-type lookup and the skipped missing-directory path.

`Widget` is declared as `class Widget` in src/models.py. There is no file
named Widget and no extension is appended. `Networking` is a folder under the
code root, so it counts as defined; a hidden folder does not. `MissingType`
has no declaration.
`GoneDir/Weather` stays unreported even though that path does not exist.
`--code-root` overrides the AGENTS.md `Code roots` list. A code root may be a
single file: `Composer` is declared in a root-level file root. With neither,
bare type names are not checked.

The second repo checks false alarms: unknown names are listed but do not fail
the run; var/const/extension count as declarations; a tail of a real path is
live; a glob, brace, vN, or host-name path is skipped; a real dead path still
fails.

The third repo checks git-ignored paths: a missing path under an ignored
folder, or matching an ignored file pattern, is reported before the repo is a
git repo and skipped after. A missing path git does not ignore still fails.
"""

import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).with_name("dead-paths.py")


def run(root, *args):
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root), *args],
        capture_output=True,
        text=True,
    )
    return proc.returncode, proc.stdout, proc.stderr


def main():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "src").mkdir()
        (root / "other").mkdir()
        (root / "src" / "models.py").write_text("class Widget:\n    pass\n", encoding="utf-8")
        (root / "src" / "Networking").mkdir()
        (root / "src" / ".Hidden").mkdir()
        (root / "docs").mkdir()
        (root / "docs" / "guide.md").write_text(
            "\n".join(
                [
                    "Defined `Widget`.",
                    "Module folder `Networking`.",
                    "Hidden folder `Hidden`.",
                    "Missing `MissingType`.",
                    "Gone directory `GoneDir/Weather`.",
                    "Live `src/models.py`.",
                    "Dead file `src/missing.py`.",
                ]
            )
            + "\n",
            encoding="utf-8",
        )
        (root / "AGENTS.md").write_text(
            "# Notes\n\n## Code roots\n\n- src\n\n## Other\n\n- not-a-root\n",
            encoding="utf-8",
        )

        code, out, err = run(root, "--doc-folder", "docs")
        assert code == 1, (code, out, err)
        assert "Widget" not in out.split(), out
        assert "Networking" not in out, out
        assert any(line.endswith(": Hidden") for line in out.splitlines()), out
        assert any(line.endswith(": MissingType") for line in out.splitlines()), out
        assert "GoneDir/Weather" not in out, out
        assert "src/models.py" not in out, out
        assert "src/missing.py" in out, out
        assert list((root / "src").glob("Widget.*")) == []

        code_over, out_over, err_over = run(root, "--doc-folder", "docs", "--code-root", "other")
        assert code_over == 1, (code_over, out_over, err_over)
        assert any(line.endswith(": Widget") for line in out_over.splitlines()), out_over
        assert "GoneDir/Weather" not in out_over, out_over

        agents = (root / "AGENTS.md").read_text(encoding="utf-8")
        (root / "AGENTS.md").write_text(agents.replace("## Code roots\n\n- src\n\n", ""))
        (root / "compose.py").write_text("class Composer:\n    pass\n", encoding="utf-8")
        (root / "docs" / "files.md").write_text("File root `Composer`.\n", encoding="utf-8")
        code_file, out_file, err_file = run(root, "--doc-folder", "docs", "--code-root", "src", "--code-root", "compose.py")
        assert code_file == 1, (code_file, out_file, err_file)
        assert "Composer" not in out_file, out_file
        assert "Widget" not in out_file.split(), out_file
        code_miss, _, err_miss = run(root, "--doc-folder", "docs", "--code-root", "nope.py")
        assert code_miss == 2 and "does not exist" in err_miss, (code_miss, err_miss)
        (root / "docs" / "files.md").unlink()

        code_none, out_none, err_none = run(root, "--doc-folder", "docs")
        assert code_none == 1, (code_none, out_none, err_none)
        assert "MissingType" not in out_none, out_none
        assert "Widget" not in out_none, out_none
        assert "src/missing.py" in out_none, out_none
        assert "GoneDir/Weather" not in out_none, out_none

        web = root / "apps" / "web"
        (web / "src").mkdir(parents=True)
        (web / "docs").mkdir()
        (web / "src" / "button.ts").write_text("export class Button {}\n", encoding="utf-8")
        (web / "AGENTS.md").write_text("`Button` `Gone`\n", encoding="utf-8")
        (web / "docs" / "notes.md").write_text("`src/button.ts` `src/gone.ts`\n", encoding="utf-8")
        (root / "AGENTS.md").write_text(agents, encoding="utf-8")
        code_area, out_area, err_area = run(root, "--doc-folder", "apps")
        assert code_area == 1, (code_area, out_area, err_area)
        assert out_area.split().count("Button") == 0, out_area
        assert "src/button.ts" not in out_area, out_area
        assert any(line.endswith(": Gone") for line in out_area.splitlines()), out_area
        assert "src/gone.ts" in out_area, out_area

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        feature = root / "App" / "Sources" / "Features" / "Map"
        feature.mkdir(parents=True)
        (root / "Tests").mkdir()
        (root / "docs").mkdir()
        (feature / "ChartHUD.swift").write_text("struct ChartHUD {}\n", encoding="utf-8")
        (root / "App" / "Sources" / "Formats.swift").write_text(
            "var BakedFormats = 1\nexport const MapView = () => null\nextension Track {}\n",
            encoding="utf-8",
        )
        (root / "Tests" / "WeatherSquareAPITests.swift").write_text("", encoding="utf-8")
        (root / "docs" / "ios.md").write_text(
            "\n".join(
                [
                    "Labels `Save` and `VStack`.",
                    "Declared `BakedFormats` `MapView` `Track`.",
                    "Tail `Features/Map/ChartHUD.swift` and `Features/Map/`.",
                    "Glob `Tests/WeatherSquare*Tests.swift` and `src/{a,b}.py`.",
                    "Hosts `host.example.dev/formats.json` and `api/vN/formats.json`.",
                ]
            )
            + "\n",
            encoding="utf-8",
        )

        code_ios, out_ios, err_ios = run(root, "--doc-folder", "docs", "--code-root", "App/Sources")
        assert code_ios == 0, (code_ios, out_ios, err_ios)
        dead_part, _, unknown_part = out_ios.partition("Unknown names")
        assert dead_part.startswith("Clean:"), out_ios
        assert {line.rsplit(": ", 1)[-1] for line in unknown_part.splitlines()[1:]} == {"Save", "VStack"}, out_ios

        with (root / "docs" / "ios.md").open("a", encoding="utf-8") as doc:
            doc.write("Gone `Map/Gone.swift` and `cp Tests/Gone.swift <dest>`.\n")
        code_gone, out_gone, err_gone = run(root, "--doc-folder", "docs", "--code-root", "App/Sources")
        assert code_gone == 1, (code_gone, out_gone, err_gone)
        dead_gone = out_gone.partition("Unknown names")[0]
        assert "Map/Gone.swift" in dead_gone and "Tests/Gone.swift" in dead_gone, out_gone

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "src").mkdir()
        (root / "build").mkdir()
        (root / "docs").mkdir()
        (root / "src" / "main.py").write_text("", encoding="utf-8")
        (root / ".gitignore").write_text("build/\n*.log\n", encoding="utf-8")
        (root / "docs" / "build.md").write_text(
            "Writes `build/report.html`, `build/out` and `logs/run.log`.\n"
            "Sibling `../build/site/index.html`.\n"
            "Gone `src/gone.py`.\n",
            encoding="utf-8",
        )

        ignored_paths = ("build/report.html", "build/out", "logs/run.log", "../build/site/index.html")
        code_plain, out_plain, err_plain = run(root, "--doc-folder", "docs")
        assert code_plain == 1, (code_plain, out_plain, err_plain)
        assert all(f": {path}\n" in out_plain for path in ignored_paths), out_plain

        subprocess.run(["git", "init", "-q", str(root)], check=True)
        code_git, out_git, err_git = run(root, "--doc-folder", "docs")
        assert code_git == 1, (code_git, out_git, err_git)
        assert out_git.splitlines() == ["docs/build.md:3: src/gone.py"], out_git

    print("ok")


if __name__ == "__main__":
    main()
