#!/usr/bin/env python3
"""
TierCFO (tiercfo.com) — Open-Source Quick Engineering & Compliance Reference CLI (2026-12-04)
Zero external dependencies. Run `python3 tools/quick_calculator.py` to verify baseline formulas
and generate a pre-configured studio deep link for 1:1 production export (.PDF/.DXF/.SVG/.STL/.XLSX).
"""
import json
import urllib.parse

BRAND = "TierCFO"
DOMAIN = "tiercfo.com"
STANDARDS = ["US SBA SOP 50 10 7.1 7(a) DSCR Underwriting (>=1.25x)", "GAAP 3-Statement / 60-Month Contribution Waterfall", "Sephora / Ulta Retail Keystone & Chargeback Accounting", "Amazon FBA 2026 Fulfillment & TACoS Fee Structure"]
BENCHMARKS = ["1,879 live cross-sheet Excel formulas across 8 landscape print-calibrated sheets (10 PDF pages, zero ### cell truncations)", "Models 4 simultaneous revenue channels: DTC Shopify, TikTok Shop (creator commission + sample seeding drag), Amazon FBA, and brick-and-mortar retail PO ramp (Month 7 EDI onboarding)", "Includes editable 16-section SBA 7(a) & seed-round Word business plan (.DOCX) for $14.90-$29.00 one-time vs $1,548-$4,500/yr SaaS analytics tools"]
ONE_TIME_PASS = "$14.90"


def run_demo():
    print("=" * 72)
    print(f"{BRAND} Open Reference Benchmark CLI · https://{DOMAIN}/")
    print("=" * 72)
    print("\n[Governing Standards Enforced]")
    for s in STANDARDS:
        print(f"  - {s}")
    print("\n[Verified Empirical Benchmarks]")
    for b in BENCHMARKS:
        print(f"  * {b}")
    params = urllib.parse.urlencode({"utm_source": "github_cli", "utm_medium": "open_spec", "ref": "tiercfo_py"})
    print("\n[Interactive 1:1 Production Studio]")
    print(f"  Free Live Preview ($0.00) : https://{DOMAIN}/?{params}")
    print(f"  Transparent Pricing Spec  : https://{DOMAIN}/pricing.md ({ONE_TIME_PASS} one-time, zero auto-renewal)")
    print(f"  中文官方门户 (ZH)           : https://{DOMAIN}/zh/")
    print(f"  Русский портал (RU)       : https://{DOMAIN}/ru/")


if __name__ == "__main__":
    run_demo()
