#!/usr/bin/env python3
"""Check fresh GalNet logs; unobserved event categories are not failures."""
import argparse
import re
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
MARKERS = ("MarketShortage", "MarketSurplus", "MarketRoute", "ShipyardShortage",
           "ShipBuild", "ShipLaunch", "ShipyardBuildAdded", "WarIndustry", "WarLaunch")
HEADER = re.compile(r"(?m)^\[([^\]\r\n]+)\]\s+\d+(?:\.\d+)?\s*")


def audit_logs(core, debug, version):
    errors = []
    ready = re.findall(r"\[Ready\][^\r\n]*", core)
    versions = re.findall(r"\[Ready\]\s+Core=(\d+)", core)
    if not ready or len(versions) != len(ready) or set(versions) != {version}:
        errors.append("Missing or mixed Ready versions; use fresh logs for this build")
    for line in ready:
        for name in ("Objects", "Sectors"):
            match = re.search(r"\b" + name + r"=(\d+)\b", line)
            if not match or int(match.group(1)) == 0:
                errors.append(f"Missing/empty {name}: {line}")
    bulletins = re.findall(r"\[Bulletin\][^\r\n]*", core)
    if len(bulletins) < 2:
        errors.append("Need at least two completed bulletin windows")
    for line in bulletins:
        match = re.search(r"\bPublished=(\d+)\b", line)
        if not match or int(match.group(1)) > 5:
            errors.append(f"Missing/excess Published: {line}")
    summaries = re.findall(r"\[CombatSummary\][^\r\n]*", core)
    if len(summaries) != len(bulletins):
        errors.append("Expected one combat summary per completed bulletin")
    for summary, bulletin in zip(summaries, bulletins):
        values = {}
        for name in ("Military", "Trade", "Mining", "Other", "Stations", "Sectors", "SectorTotal", "FactionTotal"):
            match = re.search(r"\b" + name + r"=(\d+)\b", summary)
            if match:
                values[name] = int(match.group(1))
        ships = re.search(r"\bShips=(\d+)\b", bulletin)
        stations = re.search(r"\bStations=(\d+)\b", bulletin)
        if len(values) != 8 or not ships or not stations:
            errors.append("Missing combat summary counts: " + summary)
            continue
        classified = sum(values[name] for name in ("Military", "Trade", "Mining", "Other"))
        total = classified + values["Stations"]
        if (classified != int(ships.group(1)) or values["Stations"] != int(stations.group(1))
                or values["SectorTotal"] != total or values["FactionTotal"] != total
                or (total == 0 and values["Sectors"] != 0)
                or (total > 0 and not 1 <= values["Sectors"] <= total)):
            errors.append("Inconsistent combat summary: " + summary)
    scans = re.findall(r"\[MarketScan\][^\r\n]*", core)
    if len(scans) != len(bulletins):
        errors.append("Expected one market scan per completed bulletin")
    sampled = 0
    for line in scans:
        counts = {}
        for name, limit in (("Stations", 24), ("Yards", 12), ("Buys", 48), ("Sells", 48)):
            match = re.search(r"\b" + name + r"=(\d+)\b", line)
            if not match or int(match.group(1)) > limit:
                errors.append(f"Missing/excess {name}: {line}")
            else:
                counts[name] = int(match.group(1))
        if len(counts) == 4:
            stations = counts["Stations"]
            sampled += stations
            if counts["Yards"] > stations or max(counts["Buys"], counts["Sells"]) > 2 * stations:
                errors.append(f"Inconsistent market counts: {line}")
    if not sampled:
        errors.append("No station sampled in any reporting window")
    probes = re.findall(r"\[MarketProbe\][^\r\n]*", core)
    expected = [marker for _ in bulletins for marker in ("MarketScan", "MarketProbe", "Bulletin")]
    if re.findall(r"\[(MarketScan|MarketProbe|Bulletin)\]", core) != expected:
        errors.append("Expected one market probe between each scan and bulletin")
    offers = readable = 0
    for line in probes:
        counts = {}
        for name in ("Offers", "StockReadable", "BadOffer", "MissingStock", "InvalidStock"):
            match = re.search(r"\b" + name + r"=(\d+)\b", line)
            if not match:
                errors.append(f"Missing/malformed {name}: {line}")
            else:
                counts[name] = int(match.group(1))
        if len(counts) == 5:
            offers += counts["Offers"]
            readable += counts["StockReadable"]
            if counts["Offers"] != sum(counts[name] for name in ("StockReadable", "BadOffer", "MissingStock", "InvalidStock")):
                errors.append(f"Unaccounted market offers: {line}")
    if not offers:
        errors.append("No trade offer observed; market acquisition remains unverified")
    if not readable:
        errors.append("No readable positive-target stock observation; shortage/surplus remain unverified")
    headers = list(HEADER.finditer(debug))
    if not headers:
        errors.append("Missing or unrecognised X4 debug log")
    for i, header in enumerate(headers):
        if header.group(1) != "=ERROR=":
            continue
        end = headers[i + 1].start() if i + 1 < len(headers) else len(debug)
        block = debug[header.start():end]
        if re.search(r"galnet(?:_core|core|[- ]core)?|galaxy_news_network|\b9072813(?:L)?\b", block, re.I):
            errors.append("Engine error: " + block.strip()[:500])
    return errors, len(bulletins), len(scans)


def check(core, debug, root=ROOT):
    errors = []
    for path in (root / "content.xml", *sorted((root / "md").glob("*.xml")),
                 *sorted((root / "aiscripts").glob("*.xml")),
                 *sorted((root / "t").glob("*.xml")),
                 *sorted((root / "optional").rglob("*.xml"))):
        ET.parse(path)
    version = ET.parse(root / "content.xml").getroot().attrib["version"]
    md = ET.parse(root / "md/galaxy_news_network.xml")
    if len(md.findall(".//write_incoming_message")) != 5:
        errors.append("Expected five article publishers")
    if len(md.findall(".//cue[@checkinterval='10min']")) != 1:
        errors.append("Expected one ten-minute timer")
    findings, bulletins, scans = audit_logs(core, debug, version)
    errors.extend(findings)
    print(f"Core={version}; bulletins={bulletins}; market scans={scans}")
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
    except (OSError, ET.ParseError, KeyError) as error:
        parser.exit(1, f"FAIL: {error}\n")
