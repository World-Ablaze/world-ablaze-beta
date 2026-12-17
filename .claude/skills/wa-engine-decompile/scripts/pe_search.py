"""Search hoi4.exe WITHOUT Ghidra: strings, RTTI class names, and virtual-address -> string.

  python -I pe_search.py strings <regex> [--limit N]   printable strings matching regex
  python -I pe_search.py rtti <regex>                  RTTI class names (.?AV/.?AU) matching regex
  python -I pe_search.py va <hexVA> [...]              the C string stored at each virtual address

Reads the install's hoi4.exe, located by hoi4_env.py. Read-only. This is level 0:
it proves a token or class EXISTS in the binary; it says nothing about what the code does with it.
"""
import os
import re
import struct
import sys

def load():
    # Same path resolution as the Ghidra wrappers (hoi4_env.py next to this file); nothing hard-coded.
    import importlib.util
    spec = importlib.util.spec_from_file_location("hoi4_env", os.path.join(os.path.dirname(os.path.abspath(__file__)), "hoi4_env.py"))
    env = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(env)
    install = env.resolve()["HOI4_INSTALL"]
    if not install:
        sys.exit("HOI4_INSTALL not found - run: python -I hoi4_env.py")
    with open(os.path.join(install, "hoi4.exe"), "rb") as f:
        return f.read()


def sections(d):
    pe = struct.unpack_from("<I", d, 0x3C)[0]
    ns = struct.unpack_from("<H", d, pe + 6)[0]
    osz = struct.unpack_from("<H", d, pe + 20)[0]
    base = struct.unpack_from("<Q", d, pe + 24 + 24)[0]
    sh = pe + 24 + osz
    return base, [struct.unpack_from("<8sIIII", d, sh + i * 40) for i in range(ns)]


def va_to_off(d, va):
    base, secs = sections(d)
    rva = va - base
    for _n, vs, va2, rs, rp in secs:
        if va2 <= rva < va2 + max(vs, rs):
            return rp + rva - va2
    return None


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    d = load()
    mode = argv[0]
    limit = 400
    if "--limit" in argv:
        limit = int(argv[argv.index("--limit") + 1])
    if mode == "strings":
        rx = re.compile(argv[1].encode(), re.I)
        seen = set()
        for m in re.finditer(rb"[ -~]{5,}", d):
            s = m.group(0)
            if s.startswith(b".?A") or s in seen or not rx.search(s):
                continue
            seen.add(s)
            print(s.decode("ascii")[:240])
            if len(seen) >= limit:
                print(f"... (limit {limit})")
                break
    elif mode == "rtti":
        rx = re.compile(argv[1], re.I)
        names = sorted({m.group(1).decode() for m in re.finditer(rb"\.\?A[VU]([A-Za-z0-9_@?$]{3,200}?)@@", d)})
        for n in names:
            if rx.search(n):
                print(n)
    elif mode == "va":
        for a in argv[1:]:
            o = va_to_off(d, int(a, 16))
            if o is None:
                print(a, "not in any section")
                continue
            e = d.find(b"\0", o)
            print(a, repr(d[o:min(e, o + 200)]))
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
