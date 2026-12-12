import json, subprocess, sys, shutil
from pathlib import Path
root = Path(__file__).resolve().parent
tool = shutil.which("trivy")
if not tool:
    sys.exit("Trivy missing. Install it and check trivy --version in this terminal.")
subprocess.run([tool,"--version"],check=True)
def scan(stage):
    report = root / (stage+".json")
    subprocess.run([tool,"config","--format","json","--output",str(report),str(root/stage)],check=True)
    results = json.loads(report.read_text(encoding="utf-8")).get("Results") or []
    findings = {m["ID"]:m["Title"] for item in results for m in item.get("Misconfigurations") or []}
    print(stage,findings)
    return findings
before,after=scan("before"),scan("after")
print("Removed:",sorted(before.keys()-after.keys()))
print("Remaining:",sorted(after))
if "DS-0002" not in before or "DS-0002" in after:
    sys.exit("Non-root check inconclusive or failed. Inspect both reports and verify rule IDs and checks.")
print("PASS: DS-0002 cleared. Review any remaining findings separately.")
