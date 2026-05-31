class Finding:
    def __init__(
        self,
        category,
        severity,
        file,
        line,
        title,
        details="",
        recommendations=None,
        score=0,
    ):

        self.category = category
        self.severity = severity
        self.file = file
        self.line = line
        self.title = title
        self.details = details
        self.recommendations = recommendations or []
        self.score = score

    def severity_value(self):
        values = {
            "INFO": 0,
            "LOW": 1,
            "MEDIUM": 2,
            "HIGH": 3,
            "CRITICAL": 4,
        }

        return values.get(self.severity, 0)