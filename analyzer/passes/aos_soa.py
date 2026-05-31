from analyzer.findings import Finding



def run(ctx):
    findings = []

    for file in ctx.files:

        with open(file, "r", encoding="utf-8", errors="ignore") as f:
            code = f.read()

        accesses = code.count(".")
        indexing = code.count("[")

        if accesses < 50:
            continue

        if indexing < 50:
            continue

        findings.append(
            Finding(
                category="AoS->SoA",
                severity="MEDIUM",
                file=file,
                line=1,
                title="Heavy struct field iteration detected.",
                recommendations=[
                    "Consider SoA transformation.",
                    "Use contiguous arrays per field.",
                ],
                score=accesses + indexing,
            )
        )

    return findings