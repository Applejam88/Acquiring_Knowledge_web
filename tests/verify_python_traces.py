"""Compare every trace snapshot with real CPython. Never executes user-provided code."""
from pathlib import Path
import argparse,contextlib,io,json,math,subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
SCRIPT=r'''
const {TraceEngine}=require(process.argv[1]);const cases=[];
for(const price of [0,1,30,999,1000])for(const count of [0,1,2,20])cases.push(TraceEngine.build('binding',{price,count}));
for(let minutes=0;minutes<=180;minutes++)cases.push(TraceEngine.build('division',{minutes}));
for(const name of ['小林','同學','朋友'])for(let repeat=0;repeat<=5;repeat++)cases.push(TraceEngine.build('strings',{name,repeat}));
for(const kind of ['syntax','runtime','semantic'])cases.push(TraceEngine.build('debugging',{kind}));
for(const scene of ['precedence','display'])cases.push(TraceEngine.build(scene));
process.stdout.write(JSON.stringify(cases));
'''
def verify(node):
    run=subprocess.run([node,'-e',SCRIPT,str(ROOT/'web/python-trace.js')],capture_output=True,text=True,encoding='utf-8',check=True)
    cases=json.loads(run.stdout);snapshots=0
    for case in cases:
        code=case['code'];output=io.StringIO();env={}
        try:compile(code,'<approved-test-fixture>','exec')
        except SyntaxError:
            assert len(case['steps'])==1 and case['steps'][0]['error'].startswith('SyntaxError');assert case['steps'][0]['locals']=={} and case['steps'][0]['output']==[];snapshots+=1;continue
        for step in case['steps']:
            error=None
            try:
                with contextlib.redirect_stdout(output):exec(compile(case['lines'][step['line']],'<approved-test-fixture>','exec'),env)
            except Exception as e:error=type(e).__name__
            assert error==step['error'],(case['scene'],error,step['error'])
            actual={k:dict(type=type(v).__name__,value=v) for k,v in env.items() if k!='__builtins__'}
            assert actual.keys()==step['locals'].keys(),(actual,step['locals'])
            for name,x in actual.items():
                expected=step['locals'][name];assert x['type']==expected['type'],(name,x,expected)
                assert x['value']==expected['value'] or isinstance(x['value'],float) and math.isclose(x['value'],expected['value'],rel_tol=1e-14)
            assert output.getvalue().splitlines()==step['output'],(case['scene'],output.getvalue(),step['output']);snapshots+=1
    print(f'PASS: {len(cases)} Python 3 trace scenarios, {snapshots} step snapshots match CPython {sys.version.split()[0]}')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--node',default='node');args=p.parse_args();verify(args.node)
