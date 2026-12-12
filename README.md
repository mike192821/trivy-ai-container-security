# Trivy container security lab | Promo AI

Can a Dockerfile pass every configuration check and still produce an image with vulnerable packages? In this experiment, the answer was yes. Trivy reported **254 package findings** in the baseline image. Updating six Debian packages reduced that count to **198**.

## Try the application

Open [site/index.html](site/index.html) in a local browser after cloning. A three-nearest-neighbors model averages discounts from similar examples among 12 synthetic records. Try 30 weekly sales and 400 units in stock (20%), then 90 sales and 100 units (0%). The browser computes suggestions. Python serves the files in Docker. No customer data or API keys are needed.

## Reproduce the experiment

Run each line in PowerShell from the repository root with Docker Desktop in Linux mode, Python 3 and Trivy available. Use the original insecure example for static scanning only.

~~~powershell
trivy config before
trivy config after
trivy config final
python compare.py
trivy config v2
~~~

The initial Dockerfile runs as root (DS-0002) and lacks a health check (DS-0026). The second stage selects UID and GID 10001. The final stage also checks the HTTP page. The script compares the first two stages only.

Both image builds use the original Python 3.13-slim digest for a controlled comparison. Debian repositories and Trivy databases change over time.

~~~powershell
docker build -f final/Dockerfile -t promo-ai:v1 .
docker build --no-cache -f v2/Dockerfile -t promo-ai:v2 .
trivy image --scanners vuln --format json --output v1.json promo-ai:v1
trivy image --skip-db-update --scanners vuln --format json --output v2.json promo-ai:v2
$v1 = @((Get-Content v1.json -Raw | ConvertFrom-Json).Results.Vulnerabilities | Where-Object { $_ })
$v2 = @((Get-Content v2.json -Raw | ConvertFrom-Json).Results.Vulnerabilities | Where-Object { $_ })
Compare-Object $v1 $v2 -Property PkgName,VulnerabilityID
~~~

In the comparison, <= means present only in v1 and => means present only in v2. Compare package and advisory together because one advisory can affect several packages.

## Recorded results

Trivy 0.77.0 on Linux amd64 images based on Debian 13.8. Counts represent package findings. The original base and v1 matched on package, installed version and advisory ID.

| Measure | v1 | v2 |
|---|---:|---:|
| Critical | 0 | 0 |
| High | 61 | 52 |
| Medium | 89 | 61 |
| Low | 90 | 71 |
| Unknown | 14 | 14 |
| Total | 254 | 198 |
| With a listed fix | 66 | 10 |
| Image size | 118 MB | 146 MB |

The comparison showed 56 fewer Debian findings and no new package/advisory pairs. All eight Python findings remained. The 22.05% decrease measures finding count. Exposure and business impact need separate assessment.

## Check the patched container locally

~~~powershell
docker run -d --name promo-lab-check -p 127.0.0.1:8081:8080 promo-ai:v2
docker exec promo-lab-check id
docker inspect --format='{{.State.Health.Status}}' promo-lab-check
~~~

Wait for the first health check, then verify UID 10001, healthy status and both presets at http://127.0.0.1:8081. Clean up with:

~~~powershell
docker rm -f promo-lab-check
~~~

V1 non-root execution and HTTP health were verified. V2 runtime regression testing remains pending. This local training app uses a development HTTP server and has unresolved findings. Keep it off public networks.
