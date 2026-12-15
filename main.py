# Technically True, Still Late
import os
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "line.txt")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
line = open(src).read().strip()
assert 0 < len(line) <= 180 and "\n" not in line, "exactly one line, at most 180 characters"
open(os.path.join(out, "line.txt"), "w").write(line + "\n")
print(line)
