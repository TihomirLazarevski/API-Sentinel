"""Offline contract import and explicitly configured authentication."""
import json, os, pathlib, re
import yaml

def import_openapi(path):
    p=pathlib.Path(path)
    if p.stat().st_size>2_000_000: raise ValueError('Contract too large')
    doc=yaml.safe_load(p.read_text(encoding='utf-8'))
    if not isinstance(doc,dict) or not str(doc.get('openapi','')).startswith('3.'): raise ValueError('OpenAPI 3 required')
    cases=[]; skipped=[]
    for route, operations in doc.get('paths',{}).items():
        for method, op in operations.items():
            if method not in ('get','head','options') or not isinstance(op,dict): continue
            if '{' in route or any(x.get('required') for x in operations.get('parameters',[])+op.get('parameters',[]) if isinstance(x,dict)):
                skipped.append(f'{method} {route}: parameters require manual configuration'); continue
            responses=op.get('responses',{}); codes=sorted(int(str(k)) for k in responses if str(k).isdigit() and 200<=int(str(k))<300)
            if not codes: skipped.append(f'{method} {route}: no explicit success status'); continue
            cases.append({'id':f'OAS-{len(cases)+1:03}','name':op.get('summary',f'{method.upper()} {route}'),'path':route,'method':method.upper(),'status':codes[0]})
    return {'cases':cases,'import_warnings':skipped}

def auth_headers(case, token):
    if not case.get('auth',True): return {}
    mode=case.get('auth_mode','bearer')
    if mode=='none': return {}
    if mode=='bearer': return {'Authorization':'Bearer '+token} if token else {}
    if mode=='api_key':
        name=case.get('key_header','X-API-Key')
        if not re.fullmatch(r'[A-Za-z0-9-]+',name) or name.lower() in ('host','cookie','content-length','connection','transfer-encoding'): raise ValueError('Invalid key header')
        value=os.environ.get('SENTINEL_API_KEY'); return {name:value} if value else {}
    if mode=='basic':
        import base64
        user=os.environ.get('SENTINEL_USER'); password=os.environ.get('SENTINEL_PASSWORD')
        return {'Authorization':'Basic '+base64.b64encode(f'{user}:{password}'.encode()).decode()} if user is not None and password is not None else {}
    raise ValueError('Unknown authentication mode')
