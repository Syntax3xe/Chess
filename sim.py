"""Simulator for chessLights.py: loads its functions, runs scenarios, and
draws each LED frame as an 8x8 board (rank 8 at top, file a at left)."""
import builtins, sys

src_path = sys.argv[1]
src = open(src_path, encoding="utf-8").read()
# Drop the interactive bottom of the script; keep only definitions/setup.
src = src.split("print(boardState)\t\t\t\n# CRASH FIX: askSquare()")[0]
ns = {}
exec(src, ns)

SYM = {(0, 0, 0): ".", (255, 255, 255): "#", (0, 255, 0): "L",
       (255, 255, 0): "m", (255, 0, 0): "X"}
FILES = "abcdefgh"

def name(i):
    return f"{FILES[i % 8]}{i // 8 + 1}"

def unled(led128):
    """Invert ledToSend: recover the 64 array, and check both copies agree."""
    probe = ns["ledToSend"](list(range(64)))
    assert "" not in probe, "ledToSend left some LEDs unset"
    out = [None] * 64
    for led, sq in enumerate(probe):
        c = tuple(led128[led])
        if out[sq] is not None and out[sq] != c:
            raise AssertionError(f"LED mismatch on square {sq}")
        out[sq] = c
    return out

def draw(frame64, pieces, title):
    print(f"\n  {title}")
    for r in range(7, -1, -1):
        row = []
        for f in range(8):
            i = r * 8 + f
            p = pieces[i] or "  "
            row.append(f"{SYM.get(frame64[i], '?')}{p}")
        print(f"  {r+1} " + " ".join(f"{c:<3}" for c in row))
    print("    " + " ".join(f"{c:<3}" for c in FILES))

def scenario(title, setup, lift, drop):
    ns["boardState"][:] = [""] * 64
    for sq, p in setup.items():
        ns["boardState"][ns["location"](sq)] = p
    where = ns["location"](lift)
    frames = []
    real_print = builtins.print
    ns["print"] = lambda *a: frames.append(a)
    ns["input"] = lambda prompt="": str(ns["location"](drop))
    builtins_input = builtins.input
    builtins.input = ns["input"]
    try:
        before = list(ns["boardState"])
        ns["liftedLegalMoves"](where)
    finally:
        builtins.input = builtins_input
        del ns["print"]
    print("=" * 60)
    print(f"{title}: lift {lift} ({before[where]}), drop {drop}")
    leds = [a[0] for a in frames if len(a) == 1 and isinstance(a[0], list)
            and len(a[0]) == 128]
    if leds:
        draw(unled(leds[0]), before, "Move lights  (L=lifted m=move X=capture)")
    if len(leds) > 1:
        draw(unled(leds[1]), ns["boardState"], "After drop (checkerboard reset)")

legend = "Legend: . black LED  # white LED  L green  m yellow  X red"
print(legend)
scenario("1. Test position from defaultBoard()", {"a6": "wR", "a8": "bR"}, "a6", "a8")
scenario("2. Rook mid-board, blockers", {"d4": "wR", "d7": "bP", "b4": "wP", "g4": "bN", "d1": "bQ"}, "d4", "g4")
scenario("3. White pawn on start rank w/ captures", {"e2": "wP", "d3": "bP", "f3": "wN"}, "e2", "e4")
scenario("4. White pawn on h-file edge", {"h2": "wP", "g3": "bP"}, "h2", "g3")
scenario("5. Black pawn on start rank", {"c7": "bP", "c5": "wP", "b6": "wB"}, "c7", "b6")
scenario("6. Rook on top row (old crash)", {"h8": "wR", "e8": "bK"}, "h8", "e8")
scenario("7. White pawn on a3 (double-step check)", {"a3": "wP"}, "a3", "a4")
scenario("8. Black rook (test position a8)", {"a6": "wR", "a8": "bR", "d8": "bK"}, "a8", "a6")
# Illegal drops: feed several answers; the first two must be rejected.
answers = iter(["62", "0", "40"])
ns["askSquare"].__globals__["input"] = lambda p="": next(answers)
import builtins as _b; _b.input = lambda p="": next(answers)
ns["boardState"][:] = [""] * 64
ns["boardState"][40] = "wR"; ns["boardState"][0] = "wK"
ns["liftedLegalMoves"](40)
print("after illegal drops then put-back -> wR still on 40:", ns["boardState"][40] == "wR")
