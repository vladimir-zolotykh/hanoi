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
        request.session["step"] = 0
        request.session["performed_steps"] = 0  # NEW counter
        request.session["pegs"] = {"A": list(range(n, 0, -1)), "B": [], "C": []}
        return redirect("move")
    return render(request, "hanoi_app/index.html")


def move(request):
    moves = request.session.get("moves", [])
    step = request.session.get("step", 0)
    performed_steps = request.session.get("performed_steps", 0)
    pegs = request.session.get("pegs", {"A": [], "B": [], "C": []})
    n = request.session.get("n", 3)

    if step >= len(moves):
        return redirect("done")

    src, tgt = moves[step]
    disk = pegs[src].pop()
    pegs[tgt].append(disk)
    request.session["pegs"] = pegs
    request.session["step"] = step + 1
    request.session["performed_steps"] = performed_steps + 1  # increment

    return render(
        request,
        "hanoi_app/move.html",
        {"pegs": pegs, "n": n, "performed_steps": performed_steps + 1},
    )


def done(request):
    performed_steps = request.session.get("performed_steps", 0)
    return render(request, "hanoi_app/done.html", {"performed_steps": performed_steps})
