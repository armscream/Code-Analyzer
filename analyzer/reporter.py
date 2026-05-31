
def print_finding(f):
    print(
        f"[{f.severity}] "
        f"{f.category}: "
        f"{f.file}:{f.line}"
    )

    print(f"  {f.title}")

    if f.details:
        print(f"  {f.details}")

    if f.score:
        print(f"  Score: {f.score}")

    for rec in f.recommendations:
        print(f"    Recommendation: {rec}")

    print()