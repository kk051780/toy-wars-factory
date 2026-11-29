#!/usr/bin/env python3
"""Create the playable REAL69 studio-only castle build with verified provenance.
GQ1067 host visuals + VB001 greener terrain + 3D neutral knights + VB002 walkable castle.
"""
from pathlib import Path
from hashlib import sha256
from io import BytesIO
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from urllib.request import Request, urlopen
from tempfile import TemporaryDirectory
import subprocess, os, re, json, sys

OWNER="kk051780/toy-wars-factory"
ARTIFACT=15285898682
PINNED_GQ_SHA="ab11bf436aaaa08dc55824846f238e4fde286fe30d71a1c66d73f662a94fc9fb"
ROOT=Path(__file__).resolve().parent

def digest(b): return sha256(b).hexdigest()
def require(ok,reason):
    if not ok: raise RuntimeError("VB002 BUILD FAIL: "+reason)
def get(url,token=None):
    headers={"User-Agent":"EGGRUMBLE-STUDIO-PACKAGE","Accept":"application/vnd.github+json"}
    if token: headers["Authorization"]="Bearer "+token
    return urlopen(Request(url,headers=headers),timeout=120).read()
def raw(branch,path):
    return get("https://raw.githubusercontent.com/"+OWNER+"/"+branch+"/"+path)

def scripts(buf):
    root=ET.fromstring(buf); inventory={}
    def walk(parent,path):
        for item in parent.findall("Item"):
            props=item.find("Properties")
            if props is None: continue
            name=next((n.text for n in props if n.get("name")=="Name"),"??")
            loc=path+"/"+str(name)
            if item.get("class") in ("Script","ModuleScript","LocalScript"):
                raw=next((n.text for n in props if n.get("name")=="Source"),None)
                require(raw is not None,"missing source "+loc)
                inventory[loc]=(item.get("class"),raw)
            walk(item,loc)
    walk(root,"")
    return inventory

def unique_replace(buf,old,new,label):
    require(buf.count(old)==1,label+" not unique "+str(buf.count(old)))
    return buf.replace(old,new,1)
def source(buf,name):
    matches=[(k,v) for k,v in scripts(buf).items() if k.endswith("/"+name)]
    require(len(matches)==1,"script name ambiguous "+name)
    return matches[0][1][1].encode("utf-8")
def change_source(buf,name,new,old_expected_sha=None):
    old=source(buf,name)
    if old_expected_sha:require(digest(old)==old_expected_sha,"source sha "+name)
    require(b"]]>" not in new,"CDATA unsafe")
    before=b"<![CDATA["+old+b"]]>"
    after=b"<![CDATA["+new+b"]]>"
    return unique_replace(buf,before,after,name)

def main():
    token=os.environ.get("GH_TOKEN")
    require(bool(token),"missing GH_TOKEN")
    # GitHub CLI follows the artifact service's signed redirect without
    # leaking the API bearer header to the Azure Blob download endpoint.
    with TemporaryDirectory() as dl:
        subprocess.run(["gh","run","download","46202748303","--repo",OWNER,
                        "--name","GQ1067-OWNER-PRIVATE-REAL69-VISUAL-CANDIDATE-NOT-FORMAL-RC",
                        "--dir",dl],check=True)
        b=(Path(dl)/"EGGRUMBLE_GQ1067_VISUAL_RC69_CANDIDATE.rbxlx").read_bytes()
    require(digest(b)==PINNED_GQ_SHA,"baseline GQ1067 artifact sha drift")
    original=scripts(b)
    require(len(original)==69,"expected original 69")
    # Bring in VB001 castle/grass from exact source diff; preserve every GQ1067 source.
    fieldname="EGGRUMBLE_FlagshipFieldArt"
    field=source(b,fieldname)
    require(digest(field)=="79ad29239b5868318718661ef660d8094c1de2557fb0e8df95bb0c79357d61b5","field baseline sha")
    patch=raw("art/vb001-showcase-castle-20261129","quality_gameplay/gq1068_vb001_showcase_20261129/fieldart.patch")
    with TemporaryDirectory() as d:
        path=Path(d)/"EGGRUMBLE_FlagshipFieldArt.server.luau"
        pf=Path(d)/"fieldart.patch"
        path.write_bytes(field);pf.write_bytes(patch)
        subprocess.run(["patch","--batch","--fuzz=0","-p1","-i",str(pf)],cwd=d,check=True)
        upgraded=path.read_bytes()
    require(digest(upgraded)=="a2460ae4f485f0476159a3b1495feec836ee2881df2ff74a64ff3765d40d8a8f","field patch output sha")
    b=change_source(b,fieldname,upgraded)

    # The referenced armored neutral soldiers, without touching AI/KO/game authority.
    knightname="EGGRUMBLE_ArtDistanceLOD"
    knight=source(b,knightname)
    require(digest(knight)=="0b61e7d3cc4fdefcbd024f8151713bc9a59a3efb62c23fbbc6125983fab3a52a","neutral parent sha")
    art=raw("art/gq1067-neutral-knight-presentation-20261129","quality_gameplay/gq1067_neutral_knight_20261129/NeutralKnightPresentation.luau")
    require(b"]]>" not in art,"knight unsafe")
    new=knight.decode("utf-8")
    def replace(a,old,rep):
        require(a.count(old)==1,"neutral insertion missing "+old[:45])
        return a.replace(old,rep,1)
    new=replace(new,"for _,instance in ipairs(workspace:GetDescendants()) do register(instance) end",art.decode("utf-8")+"\n\nfor _,instance in ipairs(workspace:GetDescendants()) do register(instance) end")
    new=replace(new,"local live=true\n","local live=true\nNeutralKnightPresentation.start()\n")
    new=replace(new," TeamCrests.destroy()\n"," TeamCrests.destroy()\n NeutralKnightPresentation.destroy()\n")
    b=change_source(b,knightname,new.encode("utf-8"))

    # Insert one new Studio-only owner, before the closing of the actual ServerScriptService.
    newluau=(ROOT/"EGGRUMBLE_ExplorableShowcaseCastle.server.luau").read_bytes()
    require(b"VB002_ExplorableRoyalFortress" in newluau and b"FunctionalGrandStair" in newluau,"missing walkable castle")
    require(b"]]>" not in newluau,"new source CDATA unsafe")
    service=b.index(b'<Item class="ServerScriptService"')
    end=b.index(b"</Properties>",service)+len(b"</Properties>")
    referent=max(int(x) for x in re.findall(rb'referent="(\d+)"',b))+1
    newnode=(b'\n    <Item class="Script" referent="'+str(referent).encode()+b'">\n'
          b'      <Properties>\n'
          b'        <string name="Name">EGGRUMBLE_ExplorableShowcaseCastle</string>\n'
          b'        <token name="RunContext">0</token>\n'
          b'        <string name="Source"><![CDATA['+newluau+b']]></string>\n'
          b'      </Properties>\n'
          b'    </Item>\n')
    result=b[:end]+newnode+b[end:]
    after=scripts(result)
    require(len(after)==70,"expected 70 scripts")
    require(set(after)==set(original)|{"/ServerScriptService/EGGRUMBLE_ExplorableShowcaseCastle"},"script inventory")
    changed={k for k in original if original[k]!=after[k]}
    require(changed=={"/ServerScriptService/EGGRUMBLE_FlagshipFieldArt","/StarterPlayer/StarterPlayerScripts/EGGRUMBLE_ArtDistanceLOD"},"unexpected modified owners "+str(changed))
    require(after["/ServerScriptService/EGGRUMBLE_ExplorableShowcaseCastle"][1]==newluau.decode("utf-8"),"new lua source mismatch")
    require(all(x in result for x in [b"GQ1067_Expression",b"GUARDIAN SHOP",b"VB001_",b"NeutralKnightPresentation",b"FunctionalGrandStair",b"WorkingOakGateLeaf"]),"feature markers")
    out=Path(os.environ.get("RUNNER_TEMP","/tmp"))/"EGGRUMBLE_VB002_FULL_CASTLE_STUDIO.rbxlx"
    out.write_bytes(result)
    receipt={"status":"PRIVATE_STUDIO_CANDIDATE_NOT_FORMAL_RC","file":out.name,"size":len(result),"sha256":digest(result),"old_scripts":69,"new_scripts":70,"edited_sources":["EGGRUMBLE_FlagshipFieldArt","EGGRUMBLE_ArtDistanceLOD"],"visual_baseline":"GQ1067","castle":"VB002","studio":"NOT_TESTED","publish":False}
    out.with_suffix(".json").write_text(json.dumps(receipt,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(receipt,ensure_ascii=False,indent=2))
if __name__=="__main__": main()
