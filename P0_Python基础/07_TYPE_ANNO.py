l: list[str | int] = ["A", "B", "C", 1]
s: set[str] = {"A", "B", "C"}
t: tuple[str, int, int] = ("A", 0, 1)
d: dict[str, int] = {"A": 0, "B": 1, "C": 2}

print(l, s, t, d)

def calc(scores: list[int]) -> tuple[int, int, float]:
    return max(scores), min(scores), sum(scores) / len(scores)

print(calc([1, 2, 3, 4]))
