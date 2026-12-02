import json, html, pathlib, xml.etree.ElementTree as ET

def export(results, folder):
    p=pathlib.Path(folder); p.mkdir(parents=True,exist_ok=True)
    (p/'results.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
    failures=sum(not r['passed'] for r in results)
    root=ET.Element('testsuite',name='API Sentinel',tests=str(len(results)),failures=str(failures))
    rows=[]
    for r in results:
        c=ET.SubElement(root,'testcase',name=r['id'],time=str(r['ms']/1000))
        if not r['passed']: ET.SubElement(c,'failure').text='; '.join(r['errors'])
        rows.append('<tr>'+''.join('<td>'+html.escape(str(x))+'</td>' for x in (r['id'],r['name'],'PASS' if r['passed'] else 'FAIL',r['status'],r['ms'],'; '.join(r['errors'])))+'</tr>')
    ET.ElementTree(root).write(p/'junit.xml',encoding='utf-8',xml_declaration=True)
    (p/'report.html').write_text('<!doctype html><meta charset=utf-8><title>API Sentinel</title><style>body{font:16px system-ui;margin:40px;color:#183047}table{border-collapse:collapse;width:100%}td,th{padding:12px;border-bottom:1px solid #ddd;text-align:left}th{background:#183047;color:white}</style><h1>API Sentinel | Execution report</h1><p>'+str(len(results)-failures)+' passed / '+str(failures)+' failed</p><table><tr><th>ID</th><th>Check</th><th>Result</th><th>HTTP</th><th>ms</th><th>Details</th></tr>'+''.join(rows)+'</table>',encoding='utf-8')
    import csv, uuid, datetime
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet
    from xml.sax.saxutils import escape
    with (p/'results.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f); w.writerow(['ID','Name','Passed','HTTP','Milliseconds','Errors'])
        for r in results:
            def safe(v):
                s=str(v); return "'"+s if s.startswith(('=','+','-','@','\t','\r')) else s
            w.writerow([safe(v) for v in (r['id'],r['name'],r['passed'],r['status'],r['ms'],'; '.join(r['errors']))])
    styles=getSampleStyleSheet(); story=[Paragraph('API Sentinel | Execution report',styles['Title']),Paragraph(f'{len(results)-failures} passed / {failures} failed',styles['Heading2'])]
    for r in results:
        story.extend([Paragraph(escape(f"{r['id']} | {r['name']} | {'PASS' if r['passed'] else 'FAIL'} | {r['ms']} ms"),styles['BodyText']),Paragraph(escape('; '.join(r['errors']) or 'All configured assertions passed'),styles['BodyText']),Spacer(1,8)])
    SimpleDocTemplate(str(p/'report.pdf')).build(story)
    history=p/'history'; history.mkdir(exist_ok=True)
    run_id=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S')+'-'+uuid.uuid4().hex[:8]
    (history/(run_id+'.json')).write_text(json.dumps({'run_id':run_id,'passed':len(results)-failures,'failed':failures,'results':results},indent=2),encoding='utf-8')
    allure=p/'allure-results'; allure.mkdir(exist_ok=True)
    for r in results:
        uid=uuid.uuid4().hex
        (allure/(uid+'-result.json')).write_text(json.dumps({'uuid':uid,'name':r['name'],'fullName':r['id'],'status':'passed' if r['passed'] else 'failed','statusDetails':{'message':'; '.join(r['errors'])},'stage':'finished'}),encoding='utf-8')
