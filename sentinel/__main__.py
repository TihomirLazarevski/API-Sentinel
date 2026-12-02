import argparse, os, json
from .core import load,run
from .report import export
from .advanced import import_openapi

def main():
    p=argparse.ArgumentParser(description='API Sentinel read-only QA runner'); p.add_argument('--suite'); p.add_argument('--base'); p.add_argument('--output',default='reports'); p.add_argument('--authorized',action='store_true'); p.add_argument('--import-openapi'); p.add_argument('--save-suite',default='imported.json'); a=p.parse_args()
    if a.import_openapi:
        with open(a.save_suite,'w',encoding='utf-8') as f: json.dump(import_openapi(a.import_openapi),f,indent=2)
        return 0
    if not (a.suite and a.base and a.authorized): p.error('--suite, --base and --authorized required')
    r=run(load(a.suite),a.base,os.getenv('SENTINEL_TOKEN')); export(r,a.output)
    for x in r: print(x['id'], 'PASS' if x['passed'] else 'FAIL',x['ms'],'ms', '; '.join(x['errors']))
    return int(any(not x['passed'] for x in r))
if __name__=='__main__': raise SystemExit(main())
