import os
import json
import re

LOGFILE = os.path.join(os.path.dirname(__file__), "logs", "app.log")
REPORTFILE = os.path.join(os.path.dirname(__file__), "logs", "log_analysis_report.json")


def analyze_logfile():
    if not os.path.exists(LOGFILE):
        print(f"Logdatei nicht gefunden: {LOGFILE}")
        return

    errors = []
    warnings = []
    with open(LOGFILE, "r", encoding="utf-8") as f:
        for line in f:
            if re.search(r"\berror\b", line, re.IGNORECASE):
                errors.append(line.strip())
            elif re.search(r"\bwarn(ung)?\b", line, re.IGNORECASE):
                warnings.append(line.strip())

    report = {
        "errors": errors,
        "warnings": warnings,
        "error_count": len(errors),
        "warning_count": len(warnings),
    }

    os.makedirs(os.path.dirname(REPORTFILE), exist_ok=True)
    with open(REPORTFILE, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print(f"Analyse abgeschlossen. Fehler: {len(errors)}, Warnungen: {len(warnings)}")
    print(f"Bericht gespeichert unter: {REPORTFILE}")


if __name__ == "__main__":
    analyze_logfile()
