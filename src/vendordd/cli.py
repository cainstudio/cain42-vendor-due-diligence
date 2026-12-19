from __future__ import annotations
import argparse, json
from .p10_rules import evaluate_vendor
def main(argv=None):
    p=argparse.ArgumentParser(prog='vendor-dd'); p.add_argument('sample'); a=p.parse_args(argv)
    r=evaluate_vendor(json.loads(open(a.sample).read())); print(json.dumps(r,indent=2,ensure_ascii=False))
    return 0 if r['verdict'] in ('APPROVE','CONDITIONAL') else 2
if __name__=='__main__': raise SystemExit(main())
