import threading,pytest
from http.server import ThreadingHTTPServer
from sentinel.demo import Handler
from sentinel.core import run,load
from sentinel.report import export
@pytest.fixture(scope='module')
def base():
    s=ThreadingHTTPServer(('127.0.0.1',0),Handler); t=threading.Thread(target=s.serve_forever,daemon=True); t.start(); yield f'http://127.0.0.1:{s.server_port}'; s.shutdown(); s.server_close()
@pytest.mark.parametrize('case',load('examples/demo.json')['cases'],ids=lambda c:c['id'])
def test_demo(base,case): assert run({'cases':[case]},base,'demo-token')[0]['passed']
def test_wrong_status(base): assert not run({'cases':[{'id':'x','path':'/health','status':500}]},base)[0]['passed']
def test_wrong_schema(base): assert not run({'cases':[{'id':'x','path':'/health','schema':{'type':'array'}}]},base)[0]['passed']
@pytest.mark.parametrize('path',['//example.com','https://example.com','/\\example.com'])
def test_bad_path(base,path): assert not run({'cases':[{'id':'x','path':path}]},base)[0]['passed']
def test_write_blocked(base): assert not run({'cases':[{'id':'x','path':'/health','method':'POST'}]},base)[0]['passed']
def test_report(base,tmp_path):
    export(run(load('examples/demo.json'),base,'demo-token'),tmp_path); assert all((tmp_path/x).exists() for x in ['report.html','results.json','junit.xml'])
