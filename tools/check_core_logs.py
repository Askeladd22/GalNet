#!/usr/bin/env python3
"""RC10 acceptance check. Fresh logs only; unobserved events are not failures."""
import argparse
import re
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
MARKERS = ("MarketShortage", "MarketSurplus", "MarketRoute", "ShipyardShortage",
           "ShipBuild", "ShipLaunch", "ShipyardBuildAdded", "WarIndustry", "WarLaunch")


def check(core, debug, root=ROOT):
    errors = []
    for path in (root / "content.xml", *sorted((root / "md").glob("*.xml")),
                 *sorted((root / "aiscripts").glob("*.xml"))):
        ET.parse(path)
    content = ET.parse(root / "content.xml").getroot()
    version = content.attrib["version"]
    md = ET.parse(root / "md/galaxy_news_network.xml")
    if len(md.findall(".//write_incoming_message")) != 5:
        errors.append("Expected five article publishers")
    if len(md.findall(".//cue[@checkinterval='10min']")) != 1:
        errors.append("Expected one ten-minute timer")
    versions = re.findall(r"\[Ready\]\s+Core=(\d+)", core)
    if not versions or set(versions) != {version}:
        errors.append("Missing or mixed Ready versions; use fresh logs for this build")
    bulletins = re.findall(r"\[Bulletin\][^\r\n]*\bPublished=(\d+)", core)
    if len(bulletins) < 2:
        errors.append("Need at least two completed bulletin windows")
    if any(int(count) > 5 for count in bulletins):
        errors.append("Article limit exceeded")
    scans = re.findall(r"\[MarketScan\][^\r\n]*", core)
    if not scans:
        errors.append("No market scan observed")
    for line in scans:
        for name, limit in (("Stations", 24), ("Yards", 12), ("Buys", 48), ("Sells", 48)):
            match = re.search(r"\b" + name + r"=(\d+)", line)
            if not match or int(match.group(1)) > limit:
                errors.append(f"Missing/excess {name}: {line}")
    # X4 errors are multiline; capture the context between severity headers.
    for block in re.split(r"(?m)(?=^\[=ERROR=\])", debug)[1:]:
        block = re.split(r"(?m)^\[(?:General|Scripts|Init|=WARNING=)\]", block, maxsplit=1)[0]
        if re.search(r"galnet(?:_core|core|[- ]core)?|galaxy_news_network", block, re.I):
            errors.append("Engine error: " + block.strip()[:500])
    print(f"Core={version}; bulletins={len(bulletins)}; market scans={len(scans)}")
    for marker in MARKERS:
        print(f"{marker}: {core.count('[' + marker + ']')} observed")
    for error in errors:
        print("FAIL:", error)
    print("FAIL" if errors else "PASS: limited structural/log checks; not full runtime validation")
    return int(bool(errors))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--core-log", type=Path, required=True)
    parser.add_argument("--debug-log", type=Path, required=True)
    args = parser.parse_args()
    try:
        raise SystemExit(check(args.core_log.read_text(encoding="utf-8-sig", errors="replace"),
                               args.debug_log.read_text(encoding="utf-8-sig", errors="replace")))
    except (OSError, ET.ParseError) as error:
        parser.exit(1, f"FAIL: {error}\n")
