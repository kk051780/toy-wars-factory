#!/usr/bin/env python3
"""Rebuild private Studio candidate from GitHub official exact RC69 ZIP.
No official repo branch is changed; preserves XML and all other 66 Luau source bytes.
"""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import xml.etree.ElementTree as ET
import hashlib,json

root=Path(__file__).resolve().parent
zipfile=root.parent/'EGGRUMBLE_REAL69_RC_20261128.zip'
selected=['EGGRUMBLE_SwarmCombat.luau','GQ805_LobbyGuildShop.server.luau','EGGRUMBLE_LobbyCastleModesPreview.server.luau']
source_root='sources/ServerScriptService/'
assert hashlib.sha256(zipfile.read_bytes()).hexdigest()=='d5c8bafa52eaf68f3cf22cd687268c9ce462b4d88d2ca07d0cf2369ffd967710','SOURCE_ARTIFACT_UNPINNED'
with ZipFile(zipfile) as oldzip:
    old_place=oldzip.read('EGGRUMBLE_REAL69_PRIVATE.rbxlx')
    assert hashlib.sha256(old_place).hexdigest()=='b683831faaef4eff3b93d147abd8af21d5d98da84c62560d8dc6394d8ddd6bd8'
    patched=old_place
    change={}
    for basename in selected:
        file=source_root+basename
        old=oldzip.read(file)
        new=(root/file).read_bytes()
        assert old != new
        assert b']]>' not in old and b']]>' not in new
        old_xml=b'<![CDATA['+old+b']]>'
        new_xml=b'<![CDATA['+new+b']]>'
        assert patched.count(old_xml)==1,(basename,patched.count(old_xml))
        patched=patched.replace(old_xml,new_xml,1)
        change[basename]={'old_bytes':len(old),'new_bytes':len(new),'old_sha256':hashlib.sha256(old).hexdigest(),'new_sha256':hashlib.sha256(new).hexdigest()}

    # This confirms the production-format XML parses with all original 69 scripts.
    out=root.parent/'EGGRUMBLE_GQ1067_VISUAL_RC69_CANDIDATE.rbxlx'
    out.write_bytes(patched)
    def scan(data):
        doc=ET.fromstring(data)
        res={}
        def walk(item,prefix):
            cl=item.get('class')
            props=item.find('Properties')
            name=next((c.text for c in props if c.get('name')=='Name'),None)
            path=prefix+'/'+name if prefix else name
            if cl in ('Script','ModuleScript','LocalScript'):
                source=next((c.text for c in props if c.get('name')=='Source'),None)
                assert source is not None
                res[path]=(cl,source)
            for child in item.findall('Item'):walk(child,path)
        for item in doc.findall('Item'):walk(item,'')
        return res
    before=scan(old_place);after=scan(patched)
    assert len(before)==len(after)==69,('script inventory',len(before),len(after))
    assert set(before)==set(after)
    modified=[p for p in sorted(before) if before[p]!=after[p]]
    assert len(modified)==3,modified
    assert {p.rsplit('/',1)[-1] for p in modified}=={'EGGRUMBLE_SwarmCombat','GQ805_LobbyGuildShop','EGGRUMBLE_LobbyCastleModesPreview'}
    for name in selected:
        basename=name.split('.')[0]
        p=next(p for p in modified if p.endswith('/'+basename))
        assert after[p][1].encode('utf-8')==(root/source_root/name).read_bytes()
    for p in before:
        if p not in modified:assert before[p]==after[p],('unexpected change',p)
    assert b'EGGRUMBLE_ShopPreviewOnly' in patched
    assert b'GQ1067' in patched
    assert b'P0D_ENABLE' in patched
    # Only changes the chosen Luau strings in the Place XML, no XML scaffolding or role routing.
    evidence={
      'issue':1067,'baseline_formal_rc':'d72e324fc5b92f942367c12444e8a279e974754a',
      'baseline_workflow_run':46120228455,'baseline_artifact_id':15253183390,
      'profile':'PRIVATE_COMPANION_REAL69_UNION22',
      'source_script_count':len(after),'changed_script_count':len(modified),'other_scripts_exact':len(after)-len(modified),
      'modified':modified,'source_changes':change,
      'place_bytes_before':len(old_place),'place_bytes_after':len(patched),
      'place_sha256_before':hashlib.sha256(old_place).hexdigest(),
      'place_sha256_after':hashlib.sha256(patched).hexdigest(),
      'dynamic_luau_native':'NOT_RUN','rojo':'NOT_RUN','studio':'NOT_TESTED',
      'status':'ISOLATED_CANDIDATE_NOT_FORMAL_RC','accepted_by_owner':False
    }
    (root.parent/'EGGRUMBLE_GQ1067_CANDIDATE_EVIDENCE.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
    artifact=root.parent/'EGGRUMBLE_GQ1067_VISUAL_CANDIDATE_SOURCE_AND_PLACE.zip'
    with ZipFile(artifact,'w',ZIP_DEFLATED,compresslevel=7) as pack:
        pack.write(out,out.name)
        for f in selected:pack.write(root/source_root/f,source_root+f)
        pack.write(root/'patch_visual.py','patch_visual.py')
        pack.write(root.parent/'EGGRUMBLE_GQ1067_CANDIDATE_EVIDENCE.json','EVIDENCE.json')
    print(json.dumps(evidence,ensure_ascii=False,indent=2))
    print('PLACE',out,out.stat().st_size,'B','ZIP',artifact,artifact.stat().st_size,'B')