import json, time, os, re
from urllib.parse import urlsplit
import requests
from .advanced import auth_headers
from referencing import Registry
from jsonschema import Draft202012Validator

def run(suite, base, token=None):
    u=urlsplit(base)
    if u.scheme not in ('http','https') or not u.hostname or u.username or u.password or u.query or u.fragment: raise ValueError('Invalid base URL')
    results=[]
    with requests.Session() as session:
        session.trust_env=False
        for case in suite['cases']:
            start=time.monotonic(); errors=[]; status=None
            try:
                path=case['path']; method=case.get('method','GET').upper()
                if not path.startswith('/') or path.startswith('//') or '\\' in path or '#' in path: raise ValueError('Use a relative API path')
                if method not in ('GET','HEAD','OPTIONS'): raise ValueError('Only read-only methods supported')
                headers={'Accept':'application/json'}
                headers.update(auth_headers(case,token))
                with session.request(method,base.rstrip('/')+path,headers=headers,timeout=(5,10),allow_redirects=False,stream=True) as r:
                    status=r.status_code; expected=case.get('status',200)
                    if status != expected: errors.append(f'Expected HTTP {expected}, got {status}')
                    body=bytearray()
                    for chunk in r.iter_content(65536):
                        body.extend(chunk)
                        if len(body)>2_000_000: raise ValueError('Response exceeds 2 MB limit')
                    if 'schema' in case:
                        if not any(x in r.headers.get('Content-Type','').lower() for x in ('application/json','+json')): errors.append('Expected JSON media type')
                        data=json.loads(body); validator=Draft202012Validator(case['schema'], registry=Registry()); validator.check_schema(case['schema'])
                        for e in validator.iter_errors(data): errors.append('Schema mismatch at '+ '/'.join(map(str,e.absolute_path)))
                    for name,value in case.get('header_equals',{}).items():
                        if r.headers.get(name)!=value: errors.append('Header value mismatch: '+name)
                    for key,value in case.get('json_equals',{}).items():
                        data=json.loads(body)
                        if not isinstance(data,dict) or key not in data or data[key]!=value: errors.append('JSON field mismatch: '+key)
                    for name in case.get('required_headers',[]):
                        if name not in r.headers: errors.append('Missing header: '+name)
                    for name in case.get('forbidden_headers',[]):
                        if name in r.headers: errors.append('Unexpected header: '+name)
            except Exception as e: errors.append(type(e).__name__+' during request or validation')
            ms=round((time.monotonic()-start)*1000,2)
            if ms>case.get('max_ms',float('inf')): errors.append('Latency threshold exceeded')
            results.append(dict(id=case['id'],name=case.get('name',case['id']),status=status,ms=ms,passed=not errors,errors=errors))
    return results

def load(path):
    with open(path,encoding='utf-8') as f: suite=json.load(f)
    if not isinstance(suite.get('cases'),list) or not suite['cases']: raise ValueError('Nonempty cases required')
    ids=[c['id'] for c in suite['cases']]
    if len(set(ids))!=len(ids): raise ValueError('Duplicate case IDs')
    return suite
