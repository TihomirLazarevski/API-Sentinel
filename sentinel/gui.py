import tkinter as tk
from tkinter import ttk,filedialog,messagebox
import threading,queue,os,json,webbrowser,pathlib
from .advanced import import_openapi
from .core import run,load
from .report import export

def main():
    root=tk.Tk(); root.title('API Sentinel | Enterprise Edition 2.0.0'); root.geometry('1050x650'); root.configure(padx=20,pady=20); root.minsize(850,500); style=ttk.Style(root); style.theme_use('clam'); style.configure('Treeview',rowheight=28); style.configure('Treeview.Heading',font=('Segoe UI',10,'bold'))
    ttk.Label(root,text='API SENTINEL',font=('Segoe UI',24,'bold')).pack(anchor='w'); ttk.Label(root,text='API quality and contract validation • Read-only checks').pack(anchor='w')
    base=tk.StringVar(value='http://127.0.0.1:8765'); suite=tk.StringVar(value='examples/demo.json'); authorized=tk.BooleanVar(); status=tk.StringVar(value='Ready'); q=queue.Queue()
    for label,var in [('Base URL',base),('Test suite JSON',suite)]:
        row=ttk.Frame(root); row.pack(fill='x',pady=6); ttk.Label(row,text=label,width=18).pack(side='left'); ttk.Entry(row,textvariable=var).pack(side='left',fill='x',expand=True)
        if var is suite: ttk.Button(row,text='Browse',command=lambda:suite.set(filedialog.askopenfilename(filetypes=[('JSON','*.json')]) or suite.get())).pack(side='left')
    ttk.Checkbutton(root,text='I have authorization to test this API',variable=authorized).pack(anchor='w')
    tree=ttk.Treeview(root,columns=('id','name','result','http','ms','details'),show='headings');
    for c,w in zip(tree['columns'],[90,240,80,70,80,350]): tree.heading(c,text=c.upper()); tree.column(c,width=w)
    tree.pack(fill='both',expand=True,pady=12); tree.tag_configure('PASS',foreground='#087443'); tree.tag_configure('FAIL',foreground='#b42318')
    def start():
        if not authorized.get(): messagebox.showwarning('Authorization','Confirm permission first'); return
        b,s=base.get(),suite.get(); button.config(state='disabled'); status.set('Running…'); tree.delete(*tree.get_children())
        def worker():
            try:
                r=run(load(s),b,os.getenv('SENTINEL_TOKEN')); export(r,'reports'); q.put((r,None))
            except Exception as e: q.put((None,str(e)))
        threading.Thread(target=worker,daemon=True).start()
    def poll():
        try:
            r,e=q.get_nowait(); button.config(state='normal')
            if e: status.set('Error'); messagebox.showerror('Execution',e)
            else:
                for x in r: tree.insert('','end',values=(x['id'],x['name'],'PASS' if x['passed'] else 'FAIL',x['status'],x['ms'],'; '.join(x['errors'])),tags=('PASS' if x['passed'] else 'FAIL',))
                status.set(f"{sum(x['passed'] for x in r)}/{len(r)} passed • reports/ generated")
        except queue.Empty: pass
        root.after(100,poll)
    def import_contract():
        source=filedialog.askopenfilename(filetypes=[('OpenAPI','*.json *.yaml *.yml')])
        if not source: return
        try:
            data=import_openapi(source); target=filedialog.asksaveasfilename(defaultextension='.json')
            if target:
                pathlib.Path(target).write_text(json.dumps(data,indent=2),encoding='utf-8'); suite.set(target); messagebox.showinfo('Import',f"{len(data['cases'])} cases; {len(data['import_warnings'])} skipped")
        except Exception as e: messagebox.showerror('Import',str(e))
    tools=ttk.Frame(root); tools.pack(fill='x'); ttk.Button(tools,text='Import OpenAPI',command=import_contract).pack(side='left'); ttk.Button(tools,text='Open HTML report',command=lambda:webbrowser.open(pathlib.Path('reports/report.html').resolve().as_uri())).pack(side='left'); ttk.Button(tools,text='Run history',command=lambda:webbrowser.open(pathlib.Path('reports/history').resolve().as_uri())).pack(side='left')
    button=ttk.Button(root,text='Run test suite',command=start); button.pack(anchor='w'); ttk.Label(root,textvariable=status).pack(anchor='w'); poll(); root.mainloop()
if __name__=='__main__': main()
