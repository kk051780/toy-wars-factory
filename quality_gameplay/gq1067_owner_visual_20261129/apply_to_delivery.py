#!/usr/bin/env python3
"""Apply GQ1067's three actual game source fixes to the final REAL69 delivery.

This is a post-union overlay on the verified base. It never reserializes any
other Roblox XML or silently changes the baseline union22 profile lock.
Fail closed if the real formal baseline moves; B must rebase and revalidate.
"""
from __future__ import annotations
import argparse, hashlib, io, json, os, shutil, subprocess, tempfile, zipfile
from pathlib import Path
from xml.etree import ElementTree

BASE_PLACE_SHA = "b683831faaef4eff3b93d147abd8af21d5d98da84c62560d8dc6394d8ddd6bd8"
BASE_SOURCE_SHA = {
  "ServerScriptService/EGGRUMBLE_SwarmCombat.luau":"18f777b851f259edf9c9cb9b74b7617439ccc2b439da8c8ef38bb31f5fe5837b",
  "ServerScriptService/GQ805_LobbyGuildShop.server.luau":"139fb22fd8051635dc2f5a892777983c37dbe16cf741eb82cd213a829993ba6d",
  "ServerScriptService/EGGRUMBLE_LobbyCastleModesPreview.server.luau":"ababdeef65716d1030fb4604e7be8764533a690c09ae4dc327afda3788954c92",
}
FINAL_PLACE_SHA = "a5c976845d07efc23359e8211c9591d1259a015630d156f00087ac30620126e1"
EXPECTED_NEW_SOURCE_SHA = {
  "ServerScriptService/EGGRUMBLE_SwarmCombat.luau":"32529846ffd947f1440e3784587a30aba69733345ae7bfcad6b6a28dc60bbbd2",
  "ServerScriptService/GQ805_LobbyGuildShop.server.luau":"1a3118a356dfbc8ba3583da9cc341f8f21683c2b5a1964ced30e23456cba2bcd",
  "ServerScriptService/EGGRUMBLE_LobbyCastleModesPreview.server.luau":"e3624a915b4c17d272aec53ffa19598c1ef6707bba82ecf8f138919627880bc3",
}

def sha(data:bytes)->str:
    return hashlib.sha256(data).hexdigest()

def assure(ok:bool,label:str)->None:
    if not ok: raise AssertionError("RED_GQ1067_"+label)

def source_route(project:dict)->dict[str,str]:
    routes={}
    def visit(node,path):
        if not isinstance(node,dict):return
        if "$path" in node:
            routes["/".join(path)]=node["$path"]
        for key,val in node.items():
            if not key.startswith("$"):visit(val,path+[key])
    visit(project["tree"],[])
    return routes

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--delivery",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--patch",type=Path,default=Path(__file__).with_name("patch_visual.py"))
    p.add_argument("--luau",type=Path,required=True)
    p.add_argument("--rojo",type=Path,required=True)
    p.add_argument("--head",type=str,required=True)
    a=p.parse_args()
    input_root=a.delivery.resolve()
    output_root=a.output.resolve()
    assure(input_root.is_dir(),"DELIVERY_MISSING")
    assure(not output_root.exists() and output_root!=input_root,"OUTPUT_ALREADY_EXISTS")
    assure(a.luau.resolve().is_file() and a.rojo.resolve().is_file(),"PINNED_NATIVE_BINARY_MISSING")
    output_root.parent.mkdir(parents=True,exist_ok=True)
    # Modify a private copy. Input is never touched; only a completely validated
    # directory is atomically renamed into the final artifact location.
    root=Path(tempfile.mkdtemp(prefix=".gq1067-staged-",dir=output_root.parent))
    shutil.copytree(input_root,root,dirs_exist_ok=True)
    assure(len(a.head)==40 and all(c in "0123456789abcdef" for c in a.head),"HEAD_SHA")
    place=root/"EGGRUMBLE_REAL69_PRIVATE.rbxlx"
    project=root/"EGGRUMBLE_REAL69.project.json"
    receipt=root/"REAL69_LEGACY_INTAKE_RECEIPT.json"
    assure(place.is_file() and project.is_file() and receipt.is_file(),"PRODUCTION_INPUT")
    original_place=place.read_bytes()
    assure(sha(original_place)==BASE_PLACE_SHA,"FORMAL_PARENT_CHANGED_REBASE_REQUIRED")
    before_files={n.relative_to(root/"sources").as_posix():n.read_bytes() for n in (root/"sources").rglob("*.luau")}
    assure(len(before_files)==69,"BEFORE_69")
    routes=source_route(json.loads(project.read_text(encoding="utf8")))
    assure(len(routes)==69 and set(routes.values())=={"sources/"+x for x in before_files},"ROUTE_INVENTORY")
    old={n:before_files[n] for n in BASE_SOURCE_SHA}
    for n,expected in BASE_SOURCE_SHA.items():
        assure(sha(old[n])==expected,"PREIMAGE_"+n)
    original_receipt_bytes=receipt.read_bytes()
    r=json.loads(original_receipt_bytes.decode("utf8"))
    assure(len(r["source_hashes"])==69 and r["build_head"]==a.head,"RECEIPT_HEAD")
    for route,n in routes.items():
        src=n.removeprefix("sources/")
        assure(r["source_hashes"][route]==sha(before_files[src]),"SOURCE_RECEIPT_"+route)
    patch_root=a.patch.resolve().parent
    staged=patch_root/"sources"
    assure(not staged.exists(),"STAGE_DIR_ALREADY_EXISTS")
    try:
        for n,raw in old.items():
            q=staged/n
            q.parent.mkdir(parents=True,exist_ok=True)
            q.write_bytes(raw)
        subprocess.run(["python3","-B",str(a.patch)],check=True)
        replaced={n:(staged/n).read_bytes() for n in old}
    finally:
        # Never leave generated temporary source files in the checkout.
        import shutil
        if staged.exists():shutil.rmtree(staged)
    for n,expected in EXPECTED_NEW_SOURCE_SHA.items():
        assure(sha(replaced[n])==expected,"NEW_BLOB_"+n)
    patched=original_place
    for n in sorted(replaced):
        pre=b"<![CDATA["+old[n]+b"]]>"
        post=b"<![CDATA["+replaced[n]+b"]]>"
        assure(patched.count(pre)==1 and b"]]>" not in replaced[n],"CDATA_PREIMAGE_"+n)
        patched=patched.replace(pre,post,1)
    assure(sha(patched)==FINAL_PLACE_SHA,"FINAL_PLACE_PIN")
    doc=ElementTree.fromstring(patched)
    count=sum(1 for el in doc.iter("Item") if el.get("class") in ("Script","LocalScript","ModuleScript"))
    assure(count==69,"PLACE_SCRIPT_COUNT")
    # Some unchanged original scripts use XML escape/split CDATA; only the three
    # exact preimage CDATA spans are replaced. Unmodified XML bytes stay identical.
    for n in sorted(old):
        assure(patched.count(b"<![CDATA["+replaced[n]+b"]]>")==1,"CHANGED_PLACE_SOURCE_"+n)
    # Rebuild the same selected sources independently with the pinned Luau and Rojo.
    # No new runtime owner, Remote, purchase path, collision or authority script.
    for n,raw in before_files.items():
        if n in replaced:
            (root/"sources"/n).write_bytes(replaced[n])
    with tempfile.TemporaryDirectory(prefix="gq1067-rojo-") as td:
        td=Path(td)
        rebuilt=td/"rebuilt.rbxlx"
        subprocess.run([str(a.rojo),"build",str(project),"-o",str(rebuilt)],check=True)
        rb=rebuilt.read_bytes()
        ElementTree.fromstring(rb)
        for marker in (b"GQ1067_Expression",b"GUARDIAN SHOP",b"GQ1067_",b"_FortressEntry"):
            assure(marker in rb,"ROJO_MARKER_"+str(marker))
    after_files={n.relative_to(root/"sources").as_posix():n.read_bytes() for n in (root/"sources").rglob("*.luau")}
    assure(set(after_files)==set(before_files),"UNEXPECTED_SOURCE_PATH")
    assure({k for k in before_files if before_files[k]!=after_files[k]}==set(old),"CHANGED_EXACT_THREE")
    for n in sorted(after_files):
        subprocess.run([str(a.luau),"--text",str(root/"sources"/n)],stdout=subprocess.DEVNULL,check=True)
    # Exact inverse archive stored with three original sources + original Place.
    archive=root/"OFF69_GQ1067_VISUAL_ROLLBACK.zip"
    with zipfile.ZipFile(archive,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        z.writestr("EGGRUMBLE_REAL69_PRIVATE.rbxlx",original_place)
        for n,raw in sorted(old.items()):
            z.writestr("sources/"+n,raw)
        z.writestr("REAL69_LEGACY_INTAKE_RECEIPT.json",original_receipt_bytes)
        z.writestr("RESTORE_ORDER_GQ1067.txt",
            "1. Extract original 3 sources, Place and intake receipt over post-overlay delivery.\n"
            "2. Delete GQ1067_FINAL_SOURCE_LOCK.json and GQ1067_FINAL_DELIVERY_MANIFEST.json.\n"
            "3. Validate original UNION22 parent profile lock unchanged.\n")
    # Verify inverse without modifying the selected result.
    with zipfile.ZipFile(archive) as z:
        reverse=patched
        for n in sorted(old):
            assure(z.read("sources/"+n)==old[n],"INVERSE_SOURCE_"+n)
            reverse=reverse.replace(b"<![CDATA["+replaced[n]+b"]]>",b"<![CDATA["+old[n]+b"]]>",1)
        assure(reverse==z.read("EGGRUMBLE_REAL69_PRIVATE.rbxlx")==original_place,"INVERSE_PLACE_EXACT")
        assure(z.read("REAL69_LEGACY_INTAKE_RECEIPT.json")==original_receipt_bytes,"INVERSE_RECEIPT")
    # Persist a current 69-source lock while retaining original legacy boundary records.
    lock={"schema":"GQ1067_FINAL_69_SOURCE_DELTA_LOCK_V1",
          "issue":1067,"head":a.head,"base_place":{"sha256":sha(original_place),"bytes":len(original_place)},
          "final_place":{"sha256":sha(patched),"bytes":len(patched)},
          "source_count":69,"source_paths":{n:sha(raw) for n,raw in sorted(after_files.items())},
          "changed_sources":{n:{"old":sha(old[n]),"new":sha(replaced[n])} for n in sorted(old)},
          "other_66_byte_identical":True,"inverse_archive":sha(archive.read_bytes()),
          "luau_compiled":69,"rojo":"PASS","studio":"NOT_TESTED","owner_accepted":False,
          "rc_branch":"rc/p0d-s1-kids-rc01","art_gate":"ART_NO_GO"}
    (root/"GQ1067_FINAL_SOURCE_LOCK.json").write_text(json.dumps(lock,ensure_ascii=False,sort_keys=True,indent=2)+"\n")
    for route,n in routes.items():
        r["source_hashes"][route]=sha(after_files[n.removeprefix("sources/")])
    r["private_place_bytes"]=len(patched)
    r["private_place_sha256"]=sha(patched)
    r["gq1067_visual_overlay"]={
      "issue":1067,"status":"GQ1067_OFFICIAL_BUILD_SOURCE_QA_ONLY",
      "all_69_source_lock":"GQ1067_FINAL_SOURCE_LOCK.json",
      "baseline_union22_profile_lock_unchanged":True,
      "original_3_source_inverse":"OFF69_GQ1067_VISUAL_ROLLBACK.zip",
      "other_66_sources_unchanged":True,"luau_compiled":69,"rojo":"PASS",
      "studio":"NOT_TESTED","owner_accepted":False}
    place.write_bytes(patched)
    receipt.write_text(json.dumps(r,ensure_ascii=False,sort_keys=True,indent=2)+"\n",encoding="utf8")
    manifest={"schema":"GQ1067_FINAL_DELIVERY_MANIFEST_V1","head":a.head,
       "union22_baseline_manifest_sha256":sha((root/"UNION22_DELIVERY_MANIFEST.json").read_bytes()),
       "union22_profile_lock_is_baseline_only":True,
       "final_source_lock_sha256":sha((root/"GQ1067_FINAL_SOURCE_LOCK.json").read_bytes()),
       "final_place_sha256":sha(patched),"final_place_bytes":len(patched),
       "changed_from_union22":3,"unchanged_from_union22":66,
       "rollback_zip_sha256":sha(archive.read_bytes()),
       "gameplay_studio":"NOT_TESTED","owner_accepted":False}
    (root/"GQ1067_FINAL_DELIVERY_MANIFEST.json").write_text(json.dumps(manifest,ensure_ascii=False,sort_keys=True,indent=2)+"\n")
    assure(sha(place.read_bytes())==FINAL_PLACE_SHA,"STAGED_READBACK")
    os.rename(root,output_root)
    assure(sha((output_root/"EGGRUMBLE_REAL69_PRIVATE.rbxlx").read_bytes())==FINAL_PLACE_SHA,"FINAL_PUBLISHED_READBACK")
    print("GQ1067_REAL69_FORMAL_DELIVERY_3_SOURCE_ALL69_NATIVE_ROJO_INVERSE_PASS",
          a.head,len(patched),sha(patched))

if __name__=="__main__":main()
