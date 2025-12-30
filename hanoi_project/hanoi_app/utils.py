def hanoi_moves(n, source="A", target="C", auxiliary="B"):
    moves = []

    def solve(num, src, tgt, aux):
        if num == 1:
            moves.append((src, tgt))
        else:
            solve(num - 1, src, aux, tgt)
            moves.append((src, tgt))
            solve(num - 1, aux, tgt, src)

    solve(n, source, target, auxiliary)
    return moves
