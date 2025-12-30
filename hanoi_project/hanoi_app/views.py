from django.shortcuts import render, redirect
from .utils import hanoi_moves


def index(request):
    if request.method == "POST":
        n = int(request.POST.get("disks", 3))
        if n < 3 or n > 10:
            n = 3
        moves = hanoi_moves(n)
        request.session["moves"] = moves
        request.session["n"] = n
        return redirect("step", move_index=0)
    return render(request, "hanoi_app/index.html")


def play(request):
    # legacy entry point, redirect to step 0
    return redirect("step", move_index=0)


def step(request, move_index):
    moves = request.session.get("moves", [])
    n = request.session.get("n", 3)

    # initialize pegs
    pegs = {"A": list(range(n, 0, -1)), "B": [], "C": []}

    # apply moves up to move_index
    for i in range(move_index):
        src, tgt = moves[i]
        pegs[tgt].append(pegs[src].pop())

    context = {
        "n": n,
        "pegs": pegs,
        "move_index": move_index,
        "total_moves": len(moves),
        "next_index": move_index + 1 if move_index < len(moves) else None,
    }
    return render(request, "hanoi_app/step.html", context)
