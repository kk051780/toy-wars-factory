#!/usr/bin/env python3
"""Recreate the private, local VB001 trial from the exact official RC artifact."""
from pathlib import Path
from zipfile import ZipFile
import hashlib, tempfile, subprocess, sys, xml.etree.ElementTree as ET
sha=lambda b:hashlib.sha256(b).hexdigest()
root=Path(__file__).resolve().parent
patch=root/'fieldart.patch'
assert sha(patch.read_bytes())=='d5ca98a37ca810821baeacddea118d0e13582be073f716ae837ec9c6af25c801'
with ZipFile(sys.argv[1]) as z:
    original=z.read('EGGRUMBLE_REAL69_PRIVATE.rbxlx')
    source=z.read('sources/ServerScriptService/EGGRUMBLE_FlagshipFieldArt.server.luau')
assert sha(original)=='b683831faaef4eff3b93d147abd8af21d5d98da84c62560d8dc6394d8ddd6bd8'
assert sha(source)=='79ad29239b5868318718661ef660d8094c1de2557fb0e8df95bb0c79357d61b5'
with tempfile.TemporaryDirectory() as d:
    target=Path(d)/'EGGRUMBLE_FlagshipFieldArt.server.luau'
    target.write_bytes(source)
    subprocess.run(['patch','--batch','--fuzz=0','-p1','-i',str(patch)],cwd=d,check=True)
    result=target.read_bytes()
assert sha(result)=='a2460ae4f485f0476159a3b1495feec836ee2881df2ff74a64ff3765d40d8a8f'
prefix=b'<string name="Source"><![CDATA['
suffix=b']]></string>'
before=prefix+source+suffix
after=prefix+result+suffix
assert original.count(before)==1 and b']]>' not in result
candidate=original.replace(before,after,1)
assert candidate.replace(after,before,1)==original
assert sha(candidate)=='e2913c578a8203121c412c3c0624c1199df550272acc1555886ec7284fc22262'
def inventory(data):
    out={}
    def walk(e,path):
        for node in e.findall('Item'):
            props=node.find('Properties')
            name=props.find("*[@name='Name']").text
            route=path+'/'+name
            if node.get('class') in ('Script','LocalScript','ModuleScript'):
                assert route not in out
                out[route]=(node.get('class'),props.find("*[@name='Source']").text)
            walk(node,route)
    walk(ET.fromstring(data),'')
    return out
a,b=inventory(original),inventory(candidate)
assert len(a)==len(b)==69 and a.keys()==b.keys()
assert [k for k in a if a[k]!=b[k]]==['/ServerScriptService/EGGRUMBLE_FlagshipFieldArt']
Path(sys.argv[2]).write_bytes(candidate)
print('PASS: pinned hashes, 69 sources, 68 unchanged, exact inverse; LOCAL_CANDIDATE_NOT_FORMAL')
