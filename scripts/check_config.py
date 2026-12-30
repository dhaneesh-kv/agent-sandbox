from pathlib import Path
import sys

errors = []
for file in sorted(Path("config").glob("*.yaml")):
    pairs = [l.split(":", 1) for l in file.read_text().splitlines() if ":" in l]
    data = {k.strip(): v.strip() for k, v in pairs}
    timeout = data.get("timeoutMinutes", "")
    if data.get("environment") != file.stem:
        errors.append(f"{file}: environment must be {file.stem}")
    if not timeout.isdigit() or not 1 <= int(timeout) <= 60:
        errors.append(f"{file}: timeoutMinutes must be 1 to 60")
    if data.get("healthCheckPath") not in ("/health", "/healthz"):
        errors.append(f"{file}: healthCheckPath must be /health or /healthz")

print("\n".join(errors) or "All config files are valid")
sys.exit(1 if errors else 0)
