#!/usr/bin/env python3
"""Final REAL69 neutral presentation candidate, after all existing Union22 gates.
Do not run on a different parent. This is candidate production wiring, not a writer grant.
"""
from __future__ import annotations
import argparse, hashlib, json, os, shutil, subprocess, tempfile, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
from build_neutral_knights import build, BASE_PLACE_SHA, BASE_SOURCE_SHA, PLACE, SOURCE

PROJECT="EGGRUMBLE_REAL69.project.json"
LOCK="UNION22_PROFILE_LOCK.json"
RECEIPT="REAL69_LEGACY_INTAKE_RECEIPT.json"
MANIFEST="UNION22_DELIVERY_MANIFEST.json"
FINAL_SHA="27523d9b76947bad1e6a9fc7eee793e0e7b009d56492caf8b0cb5daafc021658"
FINAL_SOURCE_SHA="e7a7e12482dba756837cbb09ccfb727f2c6ead67eae43ed98aa1fddea99381f1"
BLOCK_SHA="17fe73ebd4c61168bce3183d43ed2d59b3ebf699c25cd93cb7b0bf66cce87ddc"
FINAL_LOCK="NEUTRAL_KNIGHT_FINAL_SOURCE_LOCK.json"
FINAL_MANIFEST="NEUTRAL_KNIGHT_FINAL_DELIVERY_MANIFEST.json"
ARCHIVE="OFF69_NEUTRAL_KNIGHT_ROLLBACK.zip"
PARENT_EVIDENCE="neutral_knight_parent"
HERE=Path(__file__).resolve().parent

def require(ok,label):
    if not ok: raise ValueError("RED_NEUTRAL_KNIGHT_"+label)
def sha(raw): return hashlib.sha256(raw).hexdigest()
def identity(raw): return {"bytes":len(raw),"sha256":sha(raw)}
def write_json(path,obj):
    path.write_text(json.dumps(obj,sort_keys=True,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
def read_json(path): return json.loads(path.read_bytes())
def snapshot(root,exclude=()):
    result={}
    for p in root.rglob("*"):
        require(not p.is_symlink(),"SYMLINK:"+str(p))
        if p.is_file():
            name=p.relative_to(root).as_posix()
            if name not in exclude: result[name]=identity(p.read_bytes())
    return result
def route_map(project):
    result={}
    def visit(node,path):
        if not isinstance(node,dict): return
        if "$path" in node:
            require("/".join(path) not in result,"DUPLICATE_ROUTE")
            result["/".join(path)]=node["$path"]
        for k,v in node.items():
            if not k.startswith("$"):visit(v,path+[k])
    visit(project["tree"],[])
    return result
def place_sources(raw):
    root=ET.fromstring(raw);out={}
    def visit(item,parent):
        props=item.find("Properties")
        name=props.find("*[@name='Name']").text
        route=parent+[name]
        if item.get("class") in ("Script","LocalScript","ModuleScript"):
            key="/".join(route)
            require(key not in out,"AMBIGUOUS_PLACE_ROUTE:"+key)
            out[key]=(item.get("class"),props.find("*[@name='Source']").text.encode("utf-8"))
        for child in item.findall("Item"):visit(child,route)
    for item in root.findall("Item"):visit(item,[])
    return out

def apply(parent,out,head,luau,rojo):
    parent=parent.resolve();out=out.resolve()
    require(parent.is_dir() and not out.exists() and parent!=out and parent not in out.parents,"INPUT_OUTPUT")
    require(len(head)==40 and all(c in "0123456789abcdef" for c in head),"HEAD")
    old_place=(parent/PLACE).read_bytes()
    old_src=(parent/SOURCE).read_bytes()
    require(sha(old_place)==BASE_PLACE_SHA and sha(old_src)==BASE_SOURCE_SHA,"REBASE_REQUIRED")
    require(sha((HERE/"NeutralKnightPresentation.luau").read_bytes())==BLOCK_SHA,"ART_BLOCK_DRIFT")
    parent_manifest=read_json(parent/MANIFEST)
    before=snapshot(parent)
    # The preceding independent Union22 verifier emitted a complete exact manifest.
    require(parent_manifest["files"]=={k:v for k,v in before.items() if k!=MANIFEST},"PARENT_MANIFEST")
    parent_lock=read_json(parent/LOCK)
    receipt=read_json(parent/RECEIPT)
    require(receipt["build_head"]==head and receipt["private_place_sha256"]==BASE_PLACE_SHA,"PARENT_RECEIPT")
    routes=route_map(read_json(parent/PROJECT))
    files={n:(parent/n).read_bytes() for n in routes.values()}
    require(len(routes)==len(files)==69 and set(files)=={x for x in before if x.startswith("sources/") and x.endswith(".luau")},"SOURCE_SET")
    old_xml=place_sources(old_place)
    require(set(old_xml)==set(routes),"PARENT_XML_ROUTES")
    for route,name in routes.items():
        row=parent_lock["sources"][name.removeprefix("sources/")]
        require(row["after"]==identity(files[name]) and old_xml[route]==(row["class"],files[name])
                and receipt["source_hashes"][route]==sha(files[name]),"PARENT_SOURCE:"+route)
    out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="neutral-knight-",dir=out.parent) as tmp:
        temp=Path(tmp)
        root=temp/"delivery"
        shutil.copytree(parent,root)
        # Reuse the exact, OWNER-tried build recipe; no regenerated art or code.
        subset=temp/"base.zip"
        with zipfile.ZipFile(subset,"w") as z:
            for n in (PLACE,SOURCE,LOCK):z.write(parent/n,n)
        built=temp/"candidate.rbxlx"
        result=build(subset,built,HERE/"NeutralKnightPresentation.luau")
        raw=built.read_bytes()
        require(sha(raw)==FINAL_SHA and result["new_source_sha256"]==FINAL_SOURCE_SHA,"OWNER_TRIED_PLACE_PIN")
        xml=place_sources(raw)
        changed=[route for route in routes if xml[route]!=old_xml[route]]
        require(len(changed)==1 and routes[changed[0]]==SOURCE,"EXACT_ONE_RUNTIME_OWNER")
        new_src=xml[changed[0]][1]
        require(sha(new_src)==FINAL_SOURCE_SHA and xml[changed[0]][0]=="LocalScript","NEW_SOURCE_PIN")
        (root/SOURCE).write_bytes(new_src)
        (root/PLACE).write_bytes(raw)
        # Compile every selected source with the existing pinned Luau executable.
        for name in sorted(files):
            subprocess.run([str(luau.resolve()),"--text",str(root/name)],stdout=subprocess.DEVNULL,check=True,timeout=60)
        # Independent Rojo reconstruction; compare all routes, classes, and source bytes.
        rebuilt=temp/"rojo.rbxlx"
        subprocess.run([str(rojo.resolve()),"build",str(root/PROJECT),"-o",str(rebuilt)],check=True,timeout=120)
        require(place_sources(rebuilt.read_bytes())==xml,"ROJO_ALL69_SOURCE_CLASS_ROUTE")
        require(rebuilt.read_bytes()==raw,"ROJO_PLACE_BYTE_EXACT")
        # Actual inserted source, not a reimplemented substitute, runs PC/touch lifecycle mock.
        proc=subprocess.run(["python3",str(HERE/"test_mock.py")],capture_output=True,check=True,timeout=120)
        require(proc.stdout.count(b"PASS: 8 layouts")==2,"MOCK_PC_TOUCH")
        (root/"NEUTRAL_KNIGHT_MOCK.log").write_bytes(proc.stdout)
        # Save exact prior producer evidence, not a claim that historical gates observed the changed script.
        evidence=root/PARENT_EVIDENCE;evidence.mkdir()
        for name in (MANIFEST,RECEIPT):
            shutil.copy2(parent/name,evidence/name)
        archive=root/ARCHIVE
        with zipfile.ZipFile(archive,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
            for name in (SOURCE,PLACE,RECEIPT,MANIFEST):
                z.write(parent/name,name)
        with zipfile.ZipFile(archive) as z:
            restored=raw.replace(b"<![CDATA["+new_src+b"]]>",b"<![CDATA["+old_src+b"]]>",1)
            require(restored==z.read(PLACE)==old_place and z.read(SOURCE)==old_src,"PHYSICAL_OFF")
            require(z.read(MANIFEST)==(parent/MANIFEST).read_bytes() and z.read(RECEIPT)==(parent/RECEIPT).read_bytes(),"PARENT_METADATA_OFF")
        # Final full69 source vector and explicit previous-evidence scope.
        final_sources={route:{"class":xml[route][0],"path":name,**identity(xml[route][1])}
                       for route,name in routes.items()}
        lock={"schema":"NEUTRAL_KNIGHT_FINAL_SOURCE_LOCK_V1","head":head,"source_count":69,
              "sources":final_sources,"changed_route":changed[0],"parent_place":identity(old_place),
              "final_place":identity(raw),"previous_68_byte_identical":True,"parent_profile_lock":identity((parent/LOCK).read_bytes()),
              "parent_manifest":identity((parent/MANIFEST).read_bytes()),"rollback":identity(archive.read_bytes()),
              "luau_compiled":69,"rojo_place_byte_exact":True,"mock_pc_touch":"PASS",
              "owner_trial":"VISUAL_APPROVAL_REPORTED_20261129","owner_trial_file_identity":"NOT_INDEPENDENTLY_VERIFIED",
              "studio_all_species":"NOT_TESTED","android":"NOT_TESTED","art_gate":"ART_NO_GO"}
        write_json(root/FINAL_LOCK,lock)
        receipt["source_hashes"]={r:row["sha256"] for r,row in final_sources.items()}
        receipt["private_place_bytes"]=len(raw);receipt["private_place_sha256"]=sha(raw)
        receipt["neutral_knight_followup"]={"donor_pr":1072,"status":"FINAL_SOURCE_QA_ONLY","final_source_lock":FINAL_LOCK,
              "parent_profile_lock_is_baseline_only":True,"parent_manifest":PARENT_EVIDENCE+"/"+MANIFEST,
              "parent_receipt":PARENT_EVIDENCE+"/"+RECEIPT,"rollback":ARCHIVE,"owner_trial":"VISUAL_APPROVAL_REPORTED",
              "owner_accepted":False,"legacy_gates_scope":"EXACT_PARENT_WITH_68_UNCHANGED_SOURCES"}
        write_json(root/RECEIPT,receipt)
        # Existing manifest is updated to describe actual final bytes; the original
        # independent manifest remains byte-exact in parent evidence and rollback.
        prior_paths=set(before)
        final_before=snapshot(root,exclude=(MANIFEST,FINAL_MANIFEST))
        require(all(final_before[n]==before[n] for n in prior_paths-{MANIFEST,RECEIPT,SOURCE,PLACE}),"OTHER_PARENT_FILES_CHANGED")
        require(all(final_before[n]==before[n] for n in files if n!=SOURCE),"OTHER_68_CHANGED")
        # No cyclic manifest hashes: the supplemental manifest excludes both
        # manifests; the canonical manifest includes the supplemental manifest.
        write_json(root/FINAL_MANIFEST,{"schema":"NEUTRAL_KNIGHT_DELIVERY_V1","head":head,"current_place":PLACE,
           "files":final_before,"excluded_manifests":[MANIFEST,FINAL_MANIFEST],
           "prior_manifest":PARENT_EVIDENCE+"/"+MANIFEST,
           "prior_profile_lock_scope":"BASELINE_ONLY","final_source_lock":FINAL_LOCK})
        write_json(root/MANIFEST,{**parent_manifest,"files":snapshot(root,exclude=(MANIFEST,))})
        require((root/PLACE).read_bytes()==raw
                and read_json(root/FINAL_MANIFEST)["files"]==snapshot(root,exclude=(MANIFEST,FINAL_MANIFEST))
                and read_json(root/MANIFEST)["files"]==snapshot(root,exclude=(MANIFEST,)),"FINAL_READBACK")
        os.rename(root,out)
    print("NEUTRAL_KNIGHT_FINAL69_NATIVE_ROJO_ROLLBACK_PASS",head,len(raw),sha(raw))

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--delivery",type=Path,required=True);ap.add_argument("--output",type=Path,required=True)
    ap.add_argument("--head",required=True);ap.add_argument("--luau",type=Path,required=True);ap.add_argument("--rojo",type=Path,required=True)
    a=ap.parse_args();apply(a.delivery,a.output,a.head,a.luau,a.rojo)
