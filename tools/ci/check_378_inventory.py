#!/usr/bin/env python3
"""Seat 378 artefact-inventory scanner (pure stdlib, counts only).

Scans the working tree (excluding .git) for key-material-shaped strings
and prints ONLY counts by pattern class. It never prints a matched
value, a file name, or a line of content.

WIF-shaped hits are subclassified by internal validation only:
wif_valid_scalar1 (the known privkey-1 test vector), wif_valid_other,
and wif_shaped_invalid (prefix/checksum failure). See
experiments/batch-38/agent-378.md for the classified baseline.
Hard-fail classes (exit 1): xprv-like, PEM private-key header,
known token prefixes, secret assignments, env/key files, suspicious
file names, or any wif_valid_other.
"""
import hashlib
import os
import re
import sys

B58 = r"[1-9A-HJ-NP-Za-km-z]"
PATTERNS = {
    "wif_strict": re.compile(
        r"(?<![A-Za-z0-9])(?:5" + B58 + r"{50}|[KL]" + B58 + r"{51})(?![A-Za-z0-9])"
    ),
    "base58_51_52_any": re.compile(
        r"(?<![A-Za-z0-9])" + B58 + r"{51,52}(?![A-Za-z0-9])"
    ),
    "base58_46_50": re.compile(r"(?<![A-Za-z0-9])" + B58 + r"{46,50}(?![A-Za-z0-9])"),
    "base58_30_45": re.compile(r"(?<![A-Za-z0-9])" + B58 + r"{30,45}(?![A-Za-z0-9])"),
    "btc_legacy_addr": re.compile(r"(?<![A-Za-z0-9])[13]" + B58 + r"{25,34}(?![A-Za-z0-9])"),
    "bech32_addr": re.compile(r"(?<![A-Za-z0-9])bc1[ac-hj-np-z02-9]{8,87}(?![A-Za-z0-9])", re.I),
    "xprv_like": re.compile(r"(?<![A-Za-z0-9])[xyztuv]prv" + B58 + r"{100,120}(?![A-Za-z0-9])"),
    "xpub_like": re.compile(r"(?<![A-Za-z0-9])[xyztuv]pub" + B58 + r"{100,120}(?![A-Za-z0-9])"),
    "pem_private": re.compile("BEGIN " + r"(?:RSA |EC |OPENSSH )?" + "PRIVATE" + " KEY"),
    "hex64": re.compile(r"(?<![0-9a-fA-F])(?:0x)?[0-9a-fA-F]{64}(?![0-9a-fA-F])"),
    "hex66_pubkey": re.compile(r"(?<![0-9a-fA-F])0[23][0-9a-fA-F]{64}(?![0-9a-fA-F])"),
    "hex32_63_with_af": re.compile(
        r"(?<![0-9a-fA-F])(?:0x)?(?=[0-9a-fA-F]*[a-fA-F])[0-9a-fA-F]{32,63}(?![0-9a-fA-F])"
    ),
    "decimal_30plus": re.compile(r"(?<![0-9])[0-9]{30,}(?![0-9])"),
    "token_prefix": re.compile(
        r"ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}"
        r"|sk-[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}"
    ),
    "secret_assign": re.compile(
        r"(?i)(?:api[_-]?key|secret|password|passwd|access[_-]?token|private[_-]?key)"
        r"\s*[:=]\s*['\"][^'\"]{4,}['\"]"
    ),
    "url_credentials": re.compile(r"://[^/\s:@]+:[^/\s:@]+@"),
}
B58_ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def classify_wif_shaped(token):
    """Return subclass name only; the token itself is never printed."""
    value = 0
    for ch in token:
        value = value * 58 + B58_ALPHABET.index(ch)
    raw = value.to_bytes((value.bit_length() + 7) // 8, "big")
    raw = b"\x00" * (len(token) - len(token.lstrip("1"))) + raw
    if len(raw) not in (37, 38) or raw[0] != 0x80:
        return "wif_shaped_invalid"
    payload, checksum = raw[:-4], raw[-4:]
    digest = hashlib.sha256(hashlib.sha256(payload).digest()).digest()
    if digest[:4] != checksum:
        return "wif_shaped_invalid"
    if len(payload) == 34 and payload[-1] != 1:
        return "wif_shaped_invalid"
    scalar = int.from_bytes(payload[1:33], "big")
    return "wif_valid_scalar1" if scalar == 1 else "wif_valid_other"


QUOTED_TOKEN = re.compile(r"['\"]([1-9A-HJ-NP-Za-km-z]{4,45})['\"]")
SUSPICIOUS_NAME = re.compile(
    r"(?i)secret|private|wif|scalar|fragment|mnemonic|seed|password|credential"
)
KEY_FILE = re.compile(r"(?i)(^\.env($|\.)|\.(pem|key|p12|pfx|keystore)$)")


def main():
    if len(sys.argv) > 1:
        root = sys.argv[1]
    else:
        root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    counts = {name: 0 for name in PATTERNS}
    counts["wif_valid_scalar1"] = 0
    counts["wif_valid_other"] = 0
    counts["wif_shaped_invalid"] = 0
    counts["quoted_token_list_lines_ge4"] = 0
    counts["suspicious_filenames"] = 0
    counts["env_or_key_files"] = 0
    counts["gitignore_files"] = 0
    counts["files_scanned"] = 0
    counts["binary_files_scanned"] = 0

    for dirpath, dirnames, filenames in os.walk(root):
        if ".git" in dirnames:
            dirnames.remove(".git")
        for name in filenames:
            path = os.path.join(dirpath, name)
            counts["files_scanned"] += 1
            if name == ".gitignore":
                counts["gitignore_files"] += 1
            if SUSPICIOUS_NAME.search(name):
                counts["suspicious_filenames"] += 1
            if KEY_FILE.search(name):
                counts["env_or_key_files"] += 1
            try:
                with open(path, "rb") as fh:
                    data = fh.read()
            except OSError:
                continue
            if b"\x00" in data[:8192]:
                counts["binary_files_scanned"] += 1
            # latin-1 keeps a 1:1 byte mapping so binary files are
            # scanned for ASCII-shaped material too. Values are
            # counted, never printed.
            text = data.decode("latin-1", errors="ignore")
            for line in text.splitlines():
                for cls, pat in PATTERNS.items():
                    found = pat.findall(line)
                    counts[cls] += len(found)
                    if cls == "wif_strict":
                        for token in found:
                            counts[classify_wif_shaped(token)] += 1
                if len(QUOTED_TOKEN.findall(line)) >= 4:
                    counts["quoted_token_list_lines_ge4"] += 1

    for cls in sorted(counts):
        print(cls, counts[cls])

    hard_fail = (
        counts["xprv_like"]
        + counts["pem_private"]
        + counts["token_prefix"]
        + counts["secret_assign"]
        + counts["url_credentials"]
        + counts["env_or_key_files"]
        + counts["suspicious_filenames"]
    )
    if hard_fail or counts["wif_valid_other"]:
        print("inventory_gate FAIL")
        return 1
    print("inventory_gate PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
