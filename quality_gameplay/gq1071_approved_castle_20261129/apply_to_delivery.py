"""GQ1071 approved castle overlay, after GQ1067 verified canonical delivery.
No extra scripts, remotes, game/egg/score authority. Exact rollback.
"""
import argparse, base64, hashlib, json, pathlib, shutil, subprocess, tempfile, xml.etree.ElementTree as ET, zipfile, zlib
P=pathlib.Path
sha=lambda b:hashlib.sha256(b).hexdigest()
HERE=P(__file__).resolve().parent
PLACE='EGGRUMBLE_REAL69_PRIVATE.rbxlx'; RECEIPT='REAL69_LEGACY_INTAKE_RECEIPT.json'
LOCK='GQ1071_FINAL_SOURCE_LOCK.json'; MANIFEST='GQ1071_FINAL_DELIVERY_MANIFEST.json'; ROLLBACK='OFF69_GQ1071_APPROVED_CASTLE_ROLLBACK.zip'
def require(condition,label):
    if not condition: raise RuntimeError('RED_GQ1071_'+label)
def inventory(raw):
    result={}
    def visit(node,path):
        for child in node.findall('Item'):
            prop=child.find('Properties');name=prop.find("*[@name='Name']").text
            route='/'.join([*path,name]);cls=child.get('class')
            if cls in ('Script','LocalScript','ModuleScript'):
                source=prop.find("*[@name='Source']");require(source is not None,route)
                require(route not in result,'DUPLICATE_ROUTE')
                result[route]=(cls,sha((source.text or '').encode('utf8')))
            visit(child,[*path,name])
    visit(ET.fromstring(raw),[]);return result
def route_paths(project):
    result={}
    def visit(node,path):
        if '$path' in node: result['/'.join(path)]=node['$path']
        for k,v in node.items():
            if not k.startswith('$') and isinstance(v,dict):visit(v,[*path,k])
    visit(project['tree'],[]);return result
def apply(src,output,head,compiler=None,rojo=None,interpreter=None,local_only=False):
    m=json.loads((HERE/'castle_delta.json').read_text());src=src.resolve();output=output.resolve()
    require(not output.exists() and src!=output,'OUTPUT_EXISTS')
    require(len(head)==40 and all(c in '0123456789abcdef' for c in head),'HEAD')
    if not local_only:require(all(x and x.is_file() for x in (compiler,rojo,interpreter)),'NATIVE_TOOLS')
    original=(src/PLACE).read_bytes();require(sha(original)==m['parent_place_sha256'],'BASE_PLACE_PIN')
    oldreceipt=(src/RECEIPT).read_bytes();receipt=json.loads(oldreceipt)
    require(receipt['build_head']==head,'RECEIPT_HEAD')
    previous=json.loads((src/'GQ1067_FINAL_SOURCE_LOCK.json').read_text())
    require(previous['head']==head and previous['final_place']['sha256']==sha(original),'GQ1067_PARENT_LOCK')
    routes=route_paths(json.loads((src/'EGGRUMBLE_REAL69.project.json').read_text()))
    before={p.relative_to(src/'sources').as_posix():p.read_bytes() for p in (src/'sources').rglob('*.luau')}
    require(len(before)==len(routes)==69 and set(routes.values())=={'sources/'+k for k in before},'SOURCE_INVENTORY')
    require(all(sha(v)==previous['source_paths'][k] for k,v in before.items()),'PARENT_69_SOURCE_PIN')
    require(all(receipt['source_hashes'][k]==sha(before[v.removeprefix('sources/')]) for k,v in routes.items()),'PARENT_RECEIPT')
    after=before.copy();patched=original
    for n,v in sorted(m['sources'].items()):
        old=before[n];require(sha(old)==v['old'],'BASE_SOURCE_'+n)
        ops=json.loads(zlib.decompress(base64.b64decode(v['delta_zlib_b64'])))
        rows=old.decode('utf8').splitlines(keepends=True);last=len(rows)
        for i,j,replacement in reversed(ops):
            require(0<=i<=j<=last,'DELTA_RANGE');rows[i:j]=[replacement];last=i
        new=''.join(rows).encode('utf8');require(sha(new)==v['new'],'DELTA_OUTPUT_'+n)
        pre=b'<![CDATA['+old+b']]>';post=b'<![CDATA['+new+b']]>'
        require(patched.count(pre)==1 and b']]>' not in new,'XML_PREIMAGE_'+n)
        patched=patched.replace(pre,post,1);after[n]=new
    require(len(m['sources'])==9 and sum(before[k]!=after[k] for k in before)==9,'EXACT_9_CHANGED')
    require(sha(patched)==m['place_sha256'] and len(patched)==m['place_bytes'],'PLACE_PIN')
    expected={route:(receipt['source_classes'][route],sha(after[n.removeprefix('sources/')])) for route,n in routes.items()}
    require(inventory(patched)==expected,'PLACE_69_CLASS_SOURCE_HASH')
    reverse=patched
    for n in m['sources']:
        reverse=reverse.replace(b'<![CDATA['+after[n]+b']]>',b'<![CDATA['+before[n]+b']]>',1)
    require(reverse==original,'EXACT_INVERSE')
    output.parent.mkdir(parents=True,exist_ok=True)
    stage=P(tempfile.mkdtemp(prefix='.gq1071-',dir=output.parent))
    try:
        shutil.copytree(src,stage,dirs_exist_ok=True)
        for n in m['sources']:(stage/'sources'/n).write_bytes(after[n])
        (stage/PLACE).write_bytes(patched)
        if not local_only:
            for n in sorted(after):subprocess.run([str(compiler),'--text',str(stage/'sources'/n)],stdout=subprocess.DEVNULL,check=True)
            with tempfile.TemporaryDirectory(prefix='gq1071-native-') as d:
                d=P(d);native=d/'castle_rules_test.luau'
                shutil.copyfile(stage/'sources/ServerScriptService/EGGRUMBLE_CastleMatchRules.luau',d/'Rules.luau')
                shutil.copyfile(HERE/'castle_rules_test.luau',native)
                subprocess.run([str(interpreter),str(native)],cwd=d,check=True)
                built=d/'Rojo.rbxlx'
                subprocess.run([str(rojo),'build',str(stage/'EGGRUMBLE_REAL69.project.json'),'-o',str(built)],check=True)
                require(inventory(built.read_bytes())==expected,'ROJO_69_SOURCE_CLASS_HASH')
        with zipfile.ZipFile(stage/ROLLBACK,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
            z.writestr(PLACE,original);z.writestr(RECEIPT,oldreceipt)
            for n in m['sources']:z.writestr('sources/'+n,before[n])
        with zipfile.ZipFile(stage/ROLLBACK) as z:
            require(z.read(PLACE)==reverse and z.read(RECEIPT)==oldreceipt,'ROLLBACK_PLACE_RECEIPT')
            require(all(z.read('sources/'+n)==before[n] for n in m['sources']),'ROLLBACK_SOURCE')
        lock={'schema':'GQ1071_FINAL_69_SOURCE_DELTA_LOCK_V1','issue':1071,'head':head,'parent':m['parent'],
              'source_count':69,'changed_sources':{k:{'old':sha(before[k]),'new':sha(after[k])} for k in m['sources']},
              'source_paths':{k:sha(v) for k,v in sorted(after.items())},'other_60_byte_identical':True,
              'base_place':{'sha256':sha(original),'bytes':len(original)},'final_place':{'sha256':sha(patched),'bytes':len(patched)},
              'native_compile':69 if not local_only else 'NOT_RUN','native_rules_test':'PASS' if not local_only else 'NOT_RUN',
              'rojo':'PASS' if not local_only else 'NOT_RUN','studio':'NOT_TESTED','owner_accepted':False,'rollback_sha256':sha((stage/ROLLBACK).read_bytes())}
        (stage/LOCK).write_text(json.dumps(lock,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
        for route,n in routes.items():receipt['source_hashes'][route]=sha(after[n.removeprefix('sources/')])
        receipt['private_place_bytes']=len(patched);receipt['private_place_sha256']=sha(patched)
        receipt['gq1071_approved_castle_overlay']={'lock':LOCK,'rollback':ROLLBACK,'other_60_byte_identical':True,'studio':'NOT_TESTED','owner_accepted':False,'native_rules_test':lock['native_rules_test']}
        (stage/RECEIPT).write_text(json.dumps(receipt,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
        (stage/MANIFEST).write_text(json.dumps({'head':head,'source_lock_sha256':sha((stage/LOCK).read_bytes()),'parent_lock_sha256':sha((stage/'GQ1067_FINAL_SOURCE_LOCK.json').read_bytes()),'final_place_sha256':sha(patched),'rollback_sha256':lock['rollback_sha256'],'final_place_bytes':len(patched)},sort_keys=True,indent=2)+'\n')
        require(sha((stage/PLACE).read_bytes())==m['place_sha256'],'STAGED_READBACK');stage.rename(output)
    except BaseException:
        shutil.rmtree(stage,ignore_errors=True);raise
    print('GQ1071_APPROVED_CASTLE_69_SOURCE_EXACT_ROLLBACK',head,sha(patched),len(patched),'LOCAL_STRUCTURE_ONLY' if local_only else 'NATIVE_ROJO_RULES_PASS')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--delivery',type=P,required=True);p.add_argument('--output',type=P,required=True);p.add_argument('--head',required=True);p.add_argument('--luau',type=P);p.add_argument('--rojo',type=P);p.add_argument('--interpreter',type=P);p.add_argument('--local-only',action='store_true');a=p.parse_args();apply(a.delivery,a.output,a.head,a.luau,a.rojo,a.interpreter,a.local_only)
