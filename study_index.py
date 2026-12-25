"""Resolve local study coordinates from a compatible, user-supplied EPUB."""
from collections import defaultdict
from pathlib import Path
import re
import unicodedata
from xml.etree import ElementTree
from zipfile import BadZipFile, ZipFile

from routes import ANCHORS


def read_xml(book, member):
    # Only the named XHTML members are needed. Never unpack the archive.
    with book.open("OEBPS/" + member) as stream:
        data = stream.read(2_000_001)
    if len(data) > 2_000_000 or b"<!ENTITY" in data or b"\x00" in data:
        raise ValueError("Expected a small UTF-8 chapter without entity declarations.")
    return ElementTree.fromstring(data)


def normalize(text):
    return " ".join(re.findall(r"[^\W_]+", unicodedata.normalize("NFC", text.casefold())))


def index_entries(path: Path):
    positions = {}
    entries = defaultdict(set)
    try:
        with ZipFile(path) as book:
            for number, count in enumerate(ANCHORS, 1):
                member = f"ch{number:02}.html"
                offset = -1
                for node in read_xml(book, member).iter():
                    if re.fullmatch(r"h[1-6]", node.tag.split("}")[-1]):
                        offset += 1
                    if offset >= 0 and node.get("id"):
                        positions[member + "#" + node.get("id")] = f"{number}.{offset}"
                if offset + 1 != count:
                    raise ValueError(f"Chapter {number} differs from this study map.")
            for item in read_xml(book, "ix01.html").iterfind("./{*}body//{*}li"):
                term = next((normalize("".join(child.itertext())) for child in item
                             if child.get("data-type") == "index-term"), "")
                if term:
                    for child in item:
                        if child.get("data-type") == "index:locator":
                            entries[term].add(positions[child.get("href")])
    except (KeyError, BadZipFile, ElementTree.ParseError, RuntimeError) as exc:
        raise ValueError("Expected the compatible English EPUB with a linked index.") from exc
    if not entries:
        raise ValueError("No linked index entries found.")
    return entries


def lookup(path, query):
    entries = index_entries(path)
    term = normalize(query)
    if not term:
        raise ValueError("Supply an index term.")
    positions = entries.get(term)
    if not positions:
        positions = {ref for key, refs in entries.items()
                     if f" {term} " in f" {key} " for ref in refs}
    if not positions:
        raise ValueError("No direct index links found. Try find with a related term.")
    return sorted(positions, key=lambda s: tuple(map(int, s.split("."))))
