import json, pytest
from sentinel.advanced import import_openapi,auth_headers
from sentinel.report import export

def test_import(tmp_path):
    p=tmp_path/'api.json'; p.write_text(json.dumps({'openapi':'3.0.3','paths':{'/health':{'get':{'responses':{'200':{}}},'post':{'responses':{'201':{}}}},'/items/{id}':{'get':{'responses':{'200':{}}}}}})); r=import_openapi(p); assert len(r['cases'])==1 and len(r['import_warnings'])==1
@pytest.mark.parametrize('case,token,expected',[({},'abc',{'Authorization':'Bearer abc'}),({'auth':False},'abc',{}),({'auth_mode':'none'},'abc',{}),({},None,{})])
def test_auth(case,token,expected): assert auth_headers(case,token)==expected

def test_key(monkeypatch):
    monkeypatch.setenv('SENTINEL_API_KEY','test'); assert auth_headers({'auth_mode':'api_key'},None)=={'X-API-Key':'test'}

def test_basic(monkeypatch):
    monkeypatch.setenv('SENTINEL_USER','a'); monkeypatch.setenv('SENTINEL_PASSWORD','b'); assert auth_headers({'auth_mode':'basic'},None)=={'Authorization':'Basic YTpi'}

def test_bad_header():
    with pytest.raises(ValueError): auth_headers({'auth_mode':'api_key','key_header':'Host'},None)

def test_exports(tmp_path):
    export([dict(id='x',name='Check',passed=True,status=200,ms=2,errors=[])],tmp_path)
    assert (tmp_path/'report.pdf').read_bytes().startswith(b'%PDF'); assert (tmp_path/'results.csv').exists(); assert len(list((tmp_path/'history').glob('*.json')))==1; assert len(list((tmp_path/'allure-results').glob('*.json')))==1
