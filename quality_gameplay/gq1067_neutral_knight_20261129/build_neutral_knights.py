#!/usr/bin/env python3
"""Build a local private neutral-art candidate from the official d72e324 artifact.
This is a reproducible source overlay, not a canonical RC admission or engine test.
"""
import argparse, hashlib, json, pathlib, xml.etree.ElementTree as ET, zipfile
BASE_PLACE_SHA='b683831faaef4eff3b93d147abd8af21d5d98da84c62560d8dc6394d8ddd6bd8'
BASE_SOURCE_SHA='0b61e7d3cc4fdefcbd024f8151713bc9a59a3efb62c23fbbc6125983fab3a52a'
BASE_HEAD='d72e324fc5b92f942367c12444e8a279e974754a'
PLACE='EGGRUMBLE_REAL69_PRIVATE.rbxlx'
SOURCE='sources/StarterPlayer/StarterPlayerScripts/EGGRUMBLE_ArtDistanceLOD.client.luau'
NAME='EGGRUMBLE_ArtDistanceLOD'
def sha(b): return hashlib.sha256(b).hexdigest()
def require(ok,msg):
    if not ok: raise ValueError(msg)
def sources(root):
    result={}
    for obj in root.iter('Item'):
        if obj.get('class') not in ('Script','LocalScript','ModuleScript'): continue
        props=obj.find('Properties')
        name=props.find("*[@name='Name']").text
        src=props.find("*[@name='Source']")
        require(name not in result and src is not None,'ambiguous source '+name)
        result[name]=(obj.get('class'),src.text)
    return result
def structure(root):
    for obj in root.iter('string'):
        if obj.get('name')=='Source': obj.text='__SOURCE__'
    return ET.tostring(root)
def replace_exact(s,a,b):
    require(s.count(a)==1,'patch anchor count != 1: '+a[:100]);return s.replace(a,b,1)
def build(artifact,output,block_path):
    with zipfile.ZipFile(artifact) as z:
        raw=z.read(PLACE);source=z.read(SOURCE)
        lock=json.loads(z.read('UNION22_PROFILE_LOCK.json'))
    require(sha(raw)==BASE_PLACE_SHA,'not the exact official parent Place')
    require(sha(source)==BASE_SOURCE_SHA,'not the pinned A01 LocalScript')
    require(lock['sources'][SOURCE.removeprefix('sources/')]['after']['sha256']==BASE_SOURCE_SHA,'parent source-lock mismatch')
    before=ET.fromstring(raw);old=sources(before)
    require(len(old)==69 and old[NAME]==('LocalScript',source.decode('utf-8')),'parent source identity mismatch')
    block=block_path.read_text(encoding='utf-8')
    require(']]>' not in block,'invalid CDATA')
    new=source.decode('utf-8')
    anchor='for _,instance in ipairs(workspace:GetDescendants()) do register(instance) end'
    new=replace_exact(new,anchor,block+'\n\n'+anchor)
    new=replace_exact(new,'local live=true\n','local live=true\nNeutralKnightPresentation.start()\n')
    new=replace_exact(new,' TeamCrests.destroy()\n',' TeamCrests.destroy()\n NeutralKnightPresentation.destroy()\n')
    old_cdata=b'<![CDATA['+source+b']]>'
    new_cdata=b'<![CDATA['+new.encode('utf-8')+b']]>'
    require(raw.count(old_cdata)==1,'wrong source owner count')
    patched=raw.replace(old_cdata,new_cdata,1)
    after=ET.fromstring(patched);final=sources(after)
    require(old.keys()==final.keys() and len(final)==69,'script population changed')
    changed=[n for n in old if old[n]!=final[n]]
    require(changed==[NAME] and final[NAME]==('LocalScript',new),'changed scope is not one LocalScript')
    require(structure(before)==structure(after),'non-source XML/instance graph changed')
    require(patched.replace(new_cdata,old_cdata,1)==raw,'byte-exact OFF rollback failed')
    output.parent.mkdir(parents=True,exist_ok=True);output.write_bytes(patched)
    result={'status':'SOURCE_CANDIDATE_ONLY_NOT_RC','base_head':BASE_HEAD,'base_place_sha256':sha(raw),'place_bytes':len(patched),'place_sha256':sha(patched),'source_count':69,'changed_sources':changed,'unchanged_sources':68,'new_source_sha256':sha(new.encode()),'inserted_block_sha256':sha(block.encode()),'rollback_byte_exact':True,'non_source_graph_unchanged':True,'studio':'NOT_TESTED','official_ci':'NOT_RUN','official_rc_adoption':False}
    print(json.dumps(result,indent=2));return result
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('artifact',type=pathlib.Path);ap.add_argument('output',type=pathlib.Path);ap.add_argument('--block',type=pathlib.Path,default=pathlib.Path(__file__).with_name('NeutralKnightPresentation.luau'));args=ap.parse_args();build(args.artifact,args.output,args.block)
