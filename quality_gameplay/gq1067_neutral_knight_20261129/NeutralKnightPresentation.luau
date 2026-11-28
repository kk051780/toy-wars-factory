-- FB-008 / FB-015: reference-inspired toy-knight neutral soldiers.
-- Local rendering only. Original eight species, rigs, hitboxes and KO authority stay intact.
local NeutralKnightPresentation=(function()
 local M={}
 local FLAG="P0D_ENABLE_PRIVATE_NEUTRAL_KNIGHT_ART"
 local NAME="EGGRUMBLE_NeutralKnights_Local"
 local METAL=Enum.Material.Metal
 local CLOTH=Enum.Material.Fabric
 local PLASTIC=Enum.Material.SmoothPlastic
 local function rgb(r,g,b) return Color3.fromRGB(r,g,b) end
 local steel=rgb(69,84,104);local silver=rgb(160,179,198);local edge=rgb(211,223,233)
 local ink=rgb(22,27,36);local leather=rgb(83,48,31);local gold=rgb(218,161,62)
 local skin=rgb(255,202,47);local teeth=rgb(255,247,220)
 local profiles={
  BANNER_KNIGHT={cloth=rgb(32,88,179),trim=gold,kind="captain",face=1,crest=rgb(29,82,181)},
  TINY_SHIELD={cloth=rgb(38,92,177),trim=silver,kind="shield",face=2,crest=rgb(45,104,201)},
  SPIKE_BOAR={cloth=rgb(175,42,48),trim=silver,kind="boar",face=3,crest=rgb(179,45,46)},
  ACORN_IMP={cloth=rgb(49,107,83),trim=gold,kind="scout",face=4,crest=rgb(82,134,62)},
  SHY_WRAITH={cloth=rgb(86,61,146),trim=silver,kind="hood",face=2,crest=rgb(126,99,191)},
  ICE_SLIME={cloth=rgb(36,139,185),trim=edge,kind="frost",face=4,crest=rgb(125,213,237)},
  SPARK_GOBLIN={cloth=rgb(183,58,39),trim=gold,kind="spear",face=1,crest=rgb(214,67,40)},
  BABY_GOLEM={cloth=rgb(99,83,56),trim=gold,kind="heavy",face=3,crest=rgb(187,127,41)},
 }
 local layouts={}
 local function buildLayout(profile,detail)
  local rows={}
  local c,t,k=profile.cloth,profile.trim,profile.kind
  local heavy=k=="heavy" or k=="boar"
  local hood=k=="scout" or k=="hood"
  local breadth=heavy and 1.13 or (hood and .94 or 1)
  local function frame(x,y,z,rx,ry,rz)
   return CFrame.new(x,y,z)*CFrame.Angles(rx or 0,ry or 0,rz or 0)
  end
  local function add(name,group,cf,size,color,material,shape)
   rows[#rows+1]={name=name,group=group,cf=cf,size=size,color=color,material=material,shape=shape or "Block"}
  end
  local function block(name,group,x,y,z,sx,sy,sz,color,material,rz,rx,ry)
   add(name,group,frame(x,y,z,rx,ry,rz),Vector3.new(sx,sy,sz),color,material,"Block")
  end
  local function ball(name,group,x,y,z,sx,sy,sz,color,material)
   add(name,group,frame(x,y,z),Vector3.new(sx,sy,sz),color,material,"Ball")
  end
  local function disc(name,group,x,y,z,depth,diameter,color,material)
   add(name,group,frame(x,y,z,0,math.pi/2,0),Vector3.new(depth,diameter,diameter),color,material,"Cylinder")
  end
  local function vertical(name,group,x,y,z,height,width,depth,color,material)
   add(name,group,frame(x,y,z,0,0,math.pi/2),Vector3.new(height,width,depth),color,material,"Cylinder")
  end
  -- Ground to waist, split boots and leg armor: no single-box body.
  for _,side in ipairs({-1,1}) do
   local leg=side<0 and "legL" or "legR"
   local x=side*.39*breadth
   block("Trousers",leg,x,-.98,.02,.65,1.05,.7,ink,CLOTH)
   block("SteelBoot",leg,x,-1.67,-.14,.72,.59,.99,steel,METAL)
   if detail then
    block("ToeCap",leg,x,-1.60,-.44,.69,.35,.43,silver,METAL)
    block("ShinPlate",leg,x,-1.20,-.36,.61,.56,.19,silver,METAL)
    block("BootSole",leg,x,-1.94,-.12,.73,.12,1.03,ink,PLASTIC)
    ball("KneeRivet",leg,x,-.94,-.46,.15,.15,.09,t,METAL)
   end
  end
  block("Tunic","body",0,.10,.04,1.53*breadth,1.51,1.08,c,CLOTH)
  ball("ForgedBreastplate","body",0,.35,-.38,1.54*breadth,1.24,.47,steel,METAL)
  block("Belt","body",0,-.55,0,1.60*breadth,.24,1.20,leather,PLASTIC)
  block("Tabard","body",0,-.62,-.62,.74,.95,.13,c,CLOTH)
  if detail then
   ball("BreastplateHighlight","body",0,.49,-.57,.86,.57,.11,silver,METAL)
   block("GoldWaistBuckle","body",0,-.55,-.68,.36,.32,.11,t,METAL)
   block("BuckleInset","body",0,-.55,-.75,.21,.17,.045,ink,PLASTIC)
   for _,side in ipairs({-1,1}) do
    block("TabardPiping","body",side*.38,-.62,-.70,.065,.95,.045,t,METAL)
    block("SideTasset","body",side*.59*breadth,-.68,-.25,.42,.58,.52,steel,METAL,side*.16)
    ball("TassetRivet","body",side*.59*breadth,-.49,-.53,.14,.14,.08,t,METAL)
   end
   block("HeraldicDiamond","body",0,.26,-.65,.30,.30,.055,t,METAL,math.pi/4)
  end
  if k=="captain" or hood then
   block("Cape","body",0,-.15,.67,1.58*breadth,1.9,.20,c,CLOTH,0,-.14,0)
   if detail then
    for _,side in ipairs({-1,1}) do
     block("CapeTrim","body",side*.76,-.14,.80,.075,1.80,.05,t,METAL,0,-.14,0)
    end
   end
  end
  -- Articulated shoulders and gauntlets. Paudrons are curved steel, not neon.
  for _,side in ipairs({-1,1}) do
   local arm=side<0 and "armL" or "armR"
   local x=side*1.01*breadth
   block("UpperArm",arm,x,.18,.04,.47,1.08,.50,c,CLOTH,side*.13)
   ball("RoundedPauldron",arm,x,.68,.04,heavy and .89 or .72,.56,.84,steel,METAL)
   block("Gauntlet",arm,x,-.36,-.10,.52,.62,.59,ink,PLASTIC,side*.12)
   if detail then
    ball("PauldronRim",arm,x,.60,-.22,heavy and .85 or .69,.24,.49,silver,METAL)
    ball("PauldronRivet",arm,x,.68,-.47,.15,.15,.10,t,METAL)
    block("Vambrace",arm,x,-.15,-.23,.55,.36,.47,silver,METAL,side*.12)
    if heavy then
     add("ArmorSpike",arm,frame(x+side*.17,.98,.02,0,0,-side*.25),Vector3.new(.25,.41,.29),edge,METAL,"Wedge")
    end
   end
  end
  -- Exposed yellow toy face. The helmet brim sits ABOVE the eyes.
  vertical("ToyFace","head",0,1.52,-.035,1.02,1.16,1.10,skin,PLASTIC)
  if hood then
   ball("HoodCrown","head",0,2.02,.10,1.48,.90,1.43,c,CLOTH)
   ball("HoodBack","head",0,1.58,.39,1.40,1.30,.75,c,CLOTH)
   for _,side in ipairs({-1,1}) do
    ball("HoodSide","head",side*.60,1.60,.05,.31,1.00,1.05,c,CLOTH)
   end
  else
   ball("SteelHelmetDome","head",0,2.11,.035,1.46,.85,1.43,steel,METAL)
   vertical("HelmetBrim","head",0,1.94,.02,.17,1.51,1.46,t,METAL)
   if detail then
    ball("HelmetCrownShine","head",0,2.28,-.035,.77,.39,.95,silver,METAL)
    for _,side in ipairs({-1,1}) do
     block("HelmetCheekGuard","head",side*.59,1.65,.05,.22,.57,.62,steel,METAL,side*.10)
     ball("HelmetRivet","head",side*.52,1.94,-.52,.11,.11,.08,t,METAL)
    end
   end
  end
  -- Black eyes, directional eyebrows and an open expressive mouth.
  for _,side in ipairs({-1,1}) do
   local x=side*.225
   ball("Eye","head",x,1.58,-.555,.155,.222,.085,ink,PLASTIC)
   if detail then ball("EyeCatchlight","head",x-.023,1.63,-.604,.043,.050,.025,teeth,PLASTIC) end
   local tilt=(profile.face==4 and -side*.16 or side*.30)
   block("Eyebrow","head",x,1.77,-.548,.23,.075,.09,ink,PLASTIC,tilt)
  end
  local mouthWidth=profile.face==3 and .43 or (profile.face==4 and .29 or .36)
  ball("ExpressionMouth","head",0,1.29,-.58,mouthWidth,profile.face==4 and .145 or .23,.065,ink,PLASTIC)
  if detail then
   block("ExpressionTeeth","head",0,1.347,-.615,mouthWidth*.72,.064,.036,teeth,PLASTIC)
   ball("Nose","head",0,1.45,-.60,.13,.13,.15,skin,PLASTIC)
   if profile.face~=4 then ball("MouthInterior","head",0,1.22,-.613,mouthWidth*.43,.055,.035,rgb(202,78,55),PLASTIC) end
  end
  if k=="captain" or k=="spear" or k=="shield" then
   ball("Plume","head",0,2.60,.20,.32,.60,.72,profile.crest,CLOTH)
   if detail then ball("PlumeSweep","head",0,2.50,.50,.27,.33,.56,profile.crest,CLOTH) end
  elseif k=="boar" then
   for _,side in ipairs({-1,1}) do
    add("BoarTuskHelm","head",frame(side*.58,2.28,-.02,0,0,-side*.37),Vector3.new(.26,.56,.30),edge,METAL,"Wedge")
   end
  elseif k=="heavy" then
   block("CrownRidge","head",0,2.46,0,.32,.31,1.03,t,METAL)
  elseif k=="frost" then
   add("IceCrest","head",frame(0,2.47,.05,0,math.pi/4,0),Vector3.new(.35,.55,.39),profile.crest,METAL,"Wedge")
  end
  -- Distinct equipment silhouettes; all attachment geometry is local decoration.
  local wx=1.06*breadth
  local grip=frame(wx,-.42,-.48,0,0,-.68)
  local function weapon(name,cf,size,col,mat,shape)
   add(name,"armR",grip*cf,size,col,mat,shape)
  end
  if k=="spear" then
   grip=frame(wx,.02,-.51,0,0,-.14)
   weapon("SpearShaft",frame(0,.48,0,0,0,math.pi/2),Vector3.new(3.15,.15,.15),leather,PLASTIC,"Cylinder")
   weapon("SpearSocket",frame(0,1.94,0,0,0,math.pi/2),Vector3.new(.42,.28,.28),t,METAL,"Cylinder")
   weapon("SpearPoint",frame(0,2.26,0),Vector3.new(.44,.65,.14),edge,METAL,"Wedge")
  elseif heavy then
   grip=frame(wx,-.21,-.53,0,0,-.45)
   weapon("WarHammerHandle",frame(0,.46,0),Vector3.new(.16,1.83,.16),leather,PLASTIC,"Block")
   weapon("WarHammerHead",frame(0,1.38,0),Vector3.new(1.12,.59,.58),steel,METAL,"Block")
   if detail then
    for _,side in ipairs({-1,1}) do
     weapon("HammerCap",frame(side*.52,1.38,0),Vector3.new(.18,.65,.65),silver,METAL,"Block")
    end
   end
  else
   local length=hood and 1.10 or 1.56
   weapon("SwordGrip",frame(0,0,0),Vector3.new(.17,.46,.17),leather,PLASTIC,"Block")
   weapon("SwordCrossguard",frame(0,.29,0),Vector3.new(.63,.16,.20),t,METAL,"Block")
   weapon("SwordBlade",frame(0,.37+length*.42,0),Vector3.new(.31,length*.82,.14),silver,METAL,"Block")
   weapon("SwordPoint",frame(0,.36+length*.92,0,0,0,0),Vector3.new(.31,length*.18,.14),edge,METAL,"Wedge")
   if detail then
    weapon("BladeFuller",frame(0,.37+length*.40,-.08),Vector3.new(.065,length*.70,.045),edge,METAL,"Block")
    weapon("SwordPommel",frame(0,-.27,0),Vector3.new(.28,.22,.27),t,METAL,"Ball")
   end
  end
  if k=="shield" or k=="captain" or k=="frost" then
   local x=-1.02*breadth;local size=k=="shield" and 1.76 or 1.40
   disc("RoundShieldSteelRim","armL",x,.03,-.69,.23,size,silver,METAL)
   disc("RoundShieldPaintedFace","armL",x,.03,-.84,.11,size*.83,c,PLASTIC)
   ball("ShieldBoss","armL",x,.03,-.95,.45,.45,.30,steel,METAL)
   if detail then
    ball("ShieldBossShine","armL",x-.06,.10,-1.10,.14,.14,.055,edge,METAL)
    for i=0,7 do
     local a=i*math.pi/4
     ball("ShieldRivet","armL",x+math.cos(a)*size*.45,.03+math.sin(a)*size*.45,-.84,.105,.105,.085,t,METAL)
    end
    for _,side in ipairs({-1,1}) do
     block("ShieldChevron","armL",x+side*.31,.39,-.914,.28,.075,.055,t,METAL,-side*.68)
    end
   end
  end
  -- Real allegiance marker only; palette is species, not faction assignment.
  ball("ActualCharmSeal","body",0,.76,-.64,.30,.30,.11,rgb(117,255,174),PLASTIC)
  return rows
 end
 for species,profile in pairs(profiles) do
  layouts[species]={near=buildLayout(profile,true),mid=buildLayout(profile,false)}
 end
 local active={};local folder=nil;local horde=nil;local connection=nil
 local nextScan=0;local clockAccum=0;local failed=false
 local PART_CAP=MOBILE and 1100 or 2550
 local DETAIL_CAP=MOBILE and 10 or 24
 local RANGE=MOBILE and 100 or 165
 local PERIOD=MOBILE and 1/16 or 1/24
 local joints={armL=Vector3.new(-1.01,.65,.03),armR=Vector3.new(1.01,.65,.03),legL=Vector3.new(-.39,-.48,.02),legR=Vector3.new(.39,-.48,.02)}
 local function scaleCF(cf,scale)
  return CFrame.new(cf.Position*scale)*cf.Rotation
 end
 local function restore(record)
  for part,alpha in pairs(record.original) do
   if part.Parent then
    if records[part] then part.LocalTransparencyModifier=hidden[part] and 1 or (occluded[part] and .93 or 0)
    else part.LocalTransparencyModifier=alpha end
   end
  end
  if record.faceGui and record.faceGui.Parent then record.faceGui.Enabled=record.faceEnabled end
 end
 local function removeModel(model)
  local record=active[model];if not record then return end
  active[model]=nil;restore(record);record.visual:Destroy()
 end
 function M.clear()
  for model in pairs(active) do removeModel(model) end
  if folder then folder:Destroy();folder=nil end
  horde=nil;nextScan=0
 end
 local function hideOriginal(record)
  local model=record.model
  local function hide(part)
   if not part or not part:IsA("BasePart") then return end
   if record.original[part]==nil then record.original[part]=part.LocalTransparencyModifier end
   part.LocalTransparencyModifier=1
  end
  hide(record.root);hide(record.head);hide(model:FindFirstChild("SpeciesAccent"))
  local face=record.head:FindFirstChild("GQ1067_Expression")
  if face and face:IsA("SurfaceGui") then
   if record.faceGui~=face then record.faceGui=face;record.faceEnabled=face.Enabled end
   face.Enabled=false
  end
  local oldArt=model:FindFirstChild("EGGRUMBLE_NeutralArt_VisualOnly")
  if oldArt then for _,part in ipairs(oldArt:GetDescendants()) do hide(part) end end
 end
 local function mount(model,root,head,hum,species,tier)
  local rows=layouts[species][tier];local sc=math.clamp(root.Size.Y/2.5,.65,1.3)
  local visual=Instance.new("Model");visual.Name="Knight_"..species
  local r={model=model,root=root,head=head,hum=hum,tier=tier,species=species,visual=visual,original={},pieces={},scale=sc,frame=root.CFrame,target=root.CFrame,travelUntil=0,hitUntil=0,lastHit=model:GetAttribute("EGGRUMBLE_NeutralHitSerial"),deadAt=nil}
  local ok,err=pcall(function()
   for _,row in ipairs(rows) do
    local p=Instance.new(row.shape=="Wedge" and "WedgePart" or "Part")
    p.Name=row.name;p.Anchored=true;p.CanCollide=false;p.CanTouch=false;p.CanQuery=false
    p.CastShadow=not MOBILE and tier=="near" and (row.name=="Tunic" or row.name=="SteelHelmetDome")
    p.Material=row.material;p.Color=row.color;p.Reflectance=row.material==METAL and .07 or 0
    if row.shape=="Ball" then p.Shape=Enum.PartType.Ball elseif row.shape=="Cylinder" then p.Shape=Enum.PartType.Cylinder end
    p.Size=row.size*sc;local offset=scaleCF(row.cf,sc);p.CFrame=r.frame*offset
    p.TopSurface=Enum.SurfaceType.Smooth;p.BottomSurface=Enum.SurfaceType.Smooth
    if row.name=="ActualCharmSeal" then r.seal=p;p.Transparency=1 end
    p.Parent=visual;r.pieces[#r.pieces+1]={part=p,offset=offset,group=row.group}
   end
   visual.Parent=folder
  end)
  if not ok then visual:Destroy();error(err) end
  active[model]=r;hideOriginal(r)
  return r
 end
 local function scan(camera,now)
  local arena=CastleApproach.currentField()
  local current=arena and arena:FindFirstChild("NeutralHorde")
  if not current then M.clear();nextScan=now+.32;return end
  if current~=horde then M.clear();horde=current end
  if not folder then
   if workspace:FindFirstChild(NAME) then nextScan=now+.32;return end
   folder=Instance.new("Folder");folder.Name=NAME;folder.Parent=workspace
  end
  local player=Players.LocalPlayer
  local reduced=player and player:GetAttribute("EGGRUMBLE_ReducedEffects")==true
  local eye=camera.CFrame.Position;local ranks={}
  for _,model in ipairs(horde:GetChildren()) do
   if model:IsA("Model") and model:GetAttribute("EGGRUMBLE_Neutral")==true then
    local species=model:GetAttribute("EGGRUMBLE_NeutralSpecies")
    local root=model.PrimaryPart;local head=model:FindFirstChild("Head");local hum=model:FindFirstChildOfClass("Humanoid")
    if layouts[species] and root and head and head:IsA("BasePart") and hum and (hum.Health>0 or active[model]) then
     local d=(root.Position-eye).Magnitude
     if d<=RANGE then ranks[#ranks+1]={model=model,root=root,head=head,hum=hum,species=species,d=d} end
    end
   end
  end
  table.sort(ranks,function(a,b) return a.d<b.d end)
  local budget=PART_CAP;local detailCount=0;local wanted={}
  for _,row in ipairs(ranks) do
   local old=active[row.model]
   local nearRadius=MOBILE and 38 or 58
   if old and old.tier=="near" then nearRadius=nearRadius+7 end
   local tier=(not reduced and row.d<=nearRadius and detailCount<DETAIL_CAP) and "near" or "mid"
   if #layouts[row.species][tier]>budget then tier="mid" end
   local count=#layouts[row.species][tier]
   if count<=budget then
    budget=budget-count;if tier=="near" then detailCount=detailCount+1 end
    row.tier=tier;wanted[row.model]=row
   end
  end
  for model,r in pairs(active) do
   local row=wanted[model]
   if not row or r.tier~=row.tier or r.root~=row.root or r.head~=row.head or r.species~=row.species then removeModel(model) end
  end
  -- Bounded amortization: at most 12 rigs constructed in a single scan.
  local builds=0
  for _,row in ipairs(ranks) do
   if wanted[row.model] and not active[row.model] and row.hum.Health>0 and builds<12 then
    mount(row.model,row.root,row.head,row.hum,row.species,row.tier);builds=builds+1
   end
  end
  for _,r in pairs(active) do hideOriginal(r) end
  nextScan=now+.32
 end
 local function pose(now,dt)
  local parts,frames={},{}
  for model,r in pairs(active) do
   if model.Parent~=horde or not r.root.Parent or not r.head.Parent or not r.hum.Parent then
    removeModel(model)
   else
    local raw=r.root.CFrame
    local changed=raw~=r.target
    if (raw.Position-r.target.Position).Magnitude>.045 then r.travelUntil=now+.40 end
    r.target=raw
    if changed then r.settleUntil=now+.24 end
    local hit=model:GetAttribute("EGGRUMBLE_NeutralHitSerial")
    if type(hit)=="number" and hit~=r.lastHit then r.lastHit=hit;r.hitUntil=now+.19 end
    if r.hum.Health<=0 and not r.deadAt then r.deadAt=now end
    local friend=model:GetAttribute("EGGRUMBLE_NeutralFriendlyOwnerId")~=nil
    if r.seal and r.friend~=friend then r.friend=friend;r.seal.Transparency=friend and 0 or 1 end
    local moving=now<r.travelUntil or now<r.hitUntil or now<(r.settleUntil or 0) or r.deadAt~=nil
    -- One final rest pose, then skip idle models entirely. Mid-tier updates are
    -- rate-limited; no 110*part-count idle transform loop.
    if (moving or r.wasMoving or not r.lastPose) and (r.tier=="near" or now-(r.lastPose or -10)>=PERIOD*1.8 or not moving) then
     local elapsed=math.min(.15,now-(r.lastPose or (now-dt)))
     local delta=(raw.Position-r.frame.Position).Magnitude
     if not moving or delta>6 then r.frame=raw else r.frame=r.frame:Lerp(raw,math.min(1,elapsed*16)) end
     local stride=now<r.travelUntil and math.sin(now*12+(tonumber(model:GetAttribute("EGGRUMBLE_NeutralInstanceId")) or 0)*.7)*.31 or 0
     local hurt=now<r.hitUntil and .16 or 0
     local fall=r.deadAt and math.min(1,(now-r.deadAt)*5)*1.2 or 0
     local body=r.frame*CFrame.new(0,math.abs(stride)*.15*r.scale,0)*CFrame.Angles(-hurt,0,fall)
     local function swing(name,angle)
      local pivot=joints[name]*r.scale
      return body*CFrame.new(pivot)*CFrame.Angles(angle,0,0)*CFrame.new(-pivot)
     end
     local groups={body=body,head=body,armL=swing("armL",stride*.75),armR=swing("armR",-stride*.75-hurt),legL=swing("legL",-stride),legR=swing("legR",stride)}
     for _,row in ipairs(r.pieces) do
      parts[#parts+1]=row.part;frames[#frames+1]=groups[row.group]*row.offset
     end
     r.lastPose=now;r.wasMoving=moving
    end
   end
  end
  if #parts>0 then workspace:BulkMoveTo(parts,frames,Enum.BulkMoveMode.FireCFrameChanged) end
 end
 function M.start()
  if connection then return end
  connection=RunService.Heartbeat:Connect(function(dt)
   if failed then return end
   clockAccum=clockAccum+dt;if clockAccum<PERIOD then return end
   local elapsed=clockAccum;clockAccum=0
   local camera=workspace.CurrentCamera
   if workspace:GetAttribute(FLAG)==false or not camera then M.clear();return end
   local now=os.clock()
   local ok,err=pcall(function()
    if now>=nextScan then scan(camera,now) end
    pose(now,elapsed)
   end)
   if not ok then failed=true;M.clear();warn("[NeutralKnightPresentation] restored original visuals:",err) end
  end)
 end
 function M.destroy()
  if connection then connection:Disconnect();connection=nil end
  M.clear()
 end
 return M
end)()
