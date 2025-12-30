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
        return redirect("play")
    return render(request, "hanoi_app/index.html")


def play(request):
    moves = request.session.get("moves", [])
    n = request.session.get("n", 3)
    return render(request, "hanoi_app/play.html", {"moves": moves, "n": n})
