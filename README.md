# MarketPulse - Team g03-T19

[![Course](https://img.shields.io/badge/course-MESIFI472326-1f6feb.svg)](#)
[![ESILV A4](https://img.shields.io/badge/ESILV-A4-111827.svg)](#)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB.svg)](https://www.python.org/)

## What is MarketPulse?

MarketPulse is the ESILV A4 (Python, Git, Linux - MESIFI472326) team project. It compares one instrument with its benchmark over the same period and shows the result in the terminal and in a Dash dashboard.

> Is the selected instrument outperforming or underperforming its benchmark over the same period and frequency?

| | |
|---|---|
| Instrument | AAPL - Apple Inc. |
| Benchmark | S&P 500 (SP500) |
| Lookback | 1 month |
| Interval | Daily |

Three values answer the question: the period return of the instrument, the period return of the benchmark, and the relative performance (in percentage points). Both series are also shown in base 100.

## Provider and access mode

| | |
|---|---|
| Provider | Bloomberg stage |
| Access mode | **APPROVED_SAMPLE** |

The final run uses the instructor-approved Bloomberg sample (`data/sample/bloomberg_reference_sample.json`). It is **not** a live Bloomberg connection, and a live connection was never demonstrated by this team. APPROVED_SAMPLE is not LIVE Bloomberg evidence.

Two other providers exist in the code: `yahoo` (Yahoo Finance via `yfinance`, needs internet access) and `csv` (local teaching data). The provider is selected with the `PROVIDER` constant in `src/main.py`.

## Install

Run all commands from the repository root: the sample files are read through relative paths.

Windows (PowerShell):

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Linux / macOS:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Direct dependencies: `yfinance`, `dash`, `plotly`. Tested with Python 3.14 on Windows.

## Run

Terminal:

```bash
python src/main.py
```

Dashboard (then open http://127.0.0.1:8050/):

```bash
python src/dashboard.py
```

Stop the dashboard with `Ctrl+C`.

Expected result with the approved sample (21 sessions, 2026-09-01 to 2026-09-30):

```text
AAPL return: +6.48%
SP500 return: +2.15%
Relative performance: +4.33 percentage points
```

The dashboard shows the same provider, instrument, benchmark, lookback, interval, the three performance values and one base-100 chart with both series.

## Architecture

```text
providers -> canonical rows -> analytics.py -> build_market_snapshot() -+-> terminal (main.py)
                                                                       +-> Dash (dashboard.py)
```

```text
src/
├── main.py                       orchestration, build_market_snapshot(), terminal output
├── analytics.py                  alignment, period return, base 100, relative performance
├── dashboard.py                  Dash presentation only (reads the snapshot)
└── providers/
    ├── yahoo_provider.py         Yahoo Finance -> canonical rows
    └── bloomberg_provider.py     approved sample -> canonical rows
```

Canonical row: `{date, ticker, open, high, low, close, volume}`.

Principle: acquire once, normalize once, calculate once, present many times. The dashboard never calls a provider and never recomputes a return.

Bloomberg field mapping: [docs/BLOOMBERG_FIELD_MAPPING.md](docs/BLOOMBERG_FIELD_MAPPING.md).

## Environment constraints

- Bloomberg LIVE needs an instructor-approved Bloomberg environment. Outside it, only APPROVED_SAMPLE works, and this is the mode documented here.
- Yahoo Finance needs internet access. Two runs a few minutes apart can differ slightly when new data arrives.
- Run commands from the repository root.

## Team

| Name | GitHub |
|---|---|
| Léopold Lefébure | @LeopoldLef |
| Maxence Batongue | @Lapoutre772 |
| Alban Deboichet | @Albadu78 |
| Malo Grasmuck | @Malog7 |

Details and working agreement: [TEAM.md](TEAM.md). TD11 work split: [docs/TD11_REPARTITION.md](docs/TD11_REPARTITION.md).

## Git workflow

```text
feature branch -> commit -> push -> Pull Request -> review -> merge into team main
```

Pull Requests target `main` of the team repository, never the instructor repository. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Evidence

Each student stores their own evidence under their GitHub username:

```text
evidence/checkpoint-c/<github-username>/
```

Git history, Pull Requests and reviews are the primary proof. Screenshots complement them.

## Security

Never commit passwords, API keys, access tokens, SSH keys, Bloomberg credentials or any other secret. No evidence or provider output is fabricated when an external service is unavailable.

---

Course MESIFI472326 - Python, Git, Linux - ESILV A4 - Use case: MarketPulse
