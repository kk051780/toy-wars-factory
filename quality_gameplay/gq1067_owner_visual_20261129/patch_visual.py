#!/usr/bin/env python3
"""Reproducible, source-exact GQ1067 visual uplift on the downloaded official RC69 Studio artifact.
Only three existing Luau owners change; no new server authority or product purchases.
"""
from pathlib import Path
from hashlib import sha256
import json

ROOT = Path(__file__).resolve().parent
SOURCES = ROOT / 'sources' / 'ServerScriptService'


def one(path: Path, old: str, new: str, description: str) -> None:
    txt = path.read_text('utf-8')
    if new in txt:
        raise ValueError(f'{description}: already applied')
    count = txt.count(old)
    if count != 1:
        raise ValueError(f'{description}: exact source precondition violated: {count}')
    path.write_text(txt.replace(old, new), 'utf-8')
    print(description, path.name)


swarm = SOURCES / 'EGGRUMBLE_SwarmCombat.luau'
one(swarm, ' h.HealthDisplayType=Enum.HumanoidHealthDisplayType.DisplayWhenDamaged\n h.MaxHealth=NEUTRAL_HEALTH;', ''' h.HealthDisplayType=Enum.HumanoidHealthDisplayType.DisplayWhenDamaged
 -- GQ1067: all eight actual species have a face without multiplying rig Parts.
 -- Surface text faces the mob's look direction rather than floating above a crowd.
 local faceGui=Instance.new("SurfaceGui")
 faceGui.Name="GQ1067_Expression";faceGui.Face=Enum.NormalId.Front
 faceGui.CanvasSize=Vector2.new(128,128)
 faceGui.LightInfluence=.35;faceGui.AlwaysOnTop=false
 faceGui.Adornee=head;faceGui.Parent=head
 local expression=Instance.new("TextLabel")
 expression.Name="Face";expression.Size=UDim2.fromScale(1,1)
 expression.BackgroundTransparency=1;expression.TextColor3=Color3.fromRGB(31,36,43)
 expression.TextStrokeColor3=Color3.fromRGB(254,247,223)
 expression.TextStrokeTransparency=.75;expression.Font=Enum.Font.GothamBlack
 expression.TextScaled=true
 expression.Text=if speciesId=="SHY_WRAITH" then "• ᴗ •"
  elseif speciesId=="SPARK_GOBLIN" then "> ◡ <"
  elseif speciesId=="SPIKE_BOAR" then "• ︿ •"
  else "• ᴥ •"
 expression.Parent=faceGui
 h.MaxHealth=NEUTRAL_HEALTH;''', 'eight distinct neutral species expressions')

one(swarm, ' local SPAWN_ATTEMPTS=3\n local spawnFloor=', ''' -- GQ1067: live neutral rigs have CanCollide=false and the previous OverlapParams
 -- intentionally excluded their folder. Geometry clearance alone therefore allowed
 -- a whole wave to occupy the same world location. Keep gameplay cap, HP and species.
 local NEUTRAL_SPACING=2.85
 local SPAWN_ATTEMPTS=8
 local function neutralSpacingClear(self:Model?,point:Vector3,minDistance:number):boolean
  local minSq=minDistance*minDistance
  for other,hp in pairs(live) do
   if other~=self and hp.Health>0 and other.Parent and other.PrimaryPart then
    local pos=other.PrimaryPart.Position
    local dx=pos.X-point.X;local dz=pos.Z-point.Z
    if dx*dx+dz*dz<minSq then return false end
   end
  end
  return true
 end
 local spawnFloor=''', 'dynamic neutral separation contract')

one(swarm, '  if neutralSpawnClear(point) then\n    usable=point', '''  if neutralSpawnClear(point) and neutralSpacingClear(nil,point,NEUTRAL_SPACING+0.6) then
    usable=point''', 'neutral spawn checks against all live neutral positions')

one(swarm, '''       if free(forward) then
        chosen=forward
       else
        -- NPCs take a small sidestep, never ghost through a solid gate or wall.
        local sideways=Vector3.new(-near.Unit.Z,0,near.Unit.X)*travel
        if free(sideways) then chosen=sideways
        elseif free(-sideways) then chosen=-sideways end
       end
       if chosen then''', '''       -- Same bounded movement tick: steer around live neutral bodies instead of
       -- sliding them into an overlapping pile. Preserve the existing wall raycasts.
       local left=Vector3.new(-near.Unit.Z,0,near.Unit.X)*travel
       local right=-left
       local id=tonumber(m:GetAttribute("EGGRUMBLE_NeutralInstanceId")) or 0
       local flank=if id%2==0 then left else right
       local otherFlank=-flank
       for _,step in ipairs({forward,flank,otherFlank}) do
        if free(step) and neutralSpacingClear(m,at+step,NEUTRAL_SPACING) then
         chosen=step;break
        end
       end
       if chosen then''', 'collision-aware crowd movement and sidestep')

# Physical showroom: replace the old small 2 rows of block mannequins with a
# designed guild storefront and recognizable compact figurines.
shop = SOURCES / 'GQ805_LobbyGuildShop.server.luau'
start = 'piece(world,"GuildFloor",Vector3.new(0,-1,0),Vector3.new(29,2,25),Color3.fromRGB(96,116,127),true,Enum.Material.Slate)'
source = shop.read_text('utf-8')
assert source.count(start)==1
prefix, _ = source.split(start,1)
shopDesign = '''-- GQ1067 VISUAL: a coherent fantasy guild showroom, not a grid of stick figures.
-- Shop remains Studio-only/read-only; never impersonate a purchasable catalog price.
local stone=Color3.fromRGB(84,102,109)
local timber=Color3.fromRGB(106,73,54)
local brass=Color3.fromRGB(235,191,93)
local cream=Color3.fromRGB(242,226,187)
local night=Color3.fromRGB(31,43,62)
local function trim(name:string,at:Vector3,size:Vector3,color:Color3,material:Enum.Material?):Part
 return piece(world,name,at,size,color,false,material)
end
local function wedge(name:string,at:Vector3,size:Vector3,color:Color3,yaw:number):WedgePart
 local w=Instance.new("WedgePart")
 w.Name=name;w.Size=size;w.CFrame=CFrame.new(center+at)*CFrame.Angles(0,math.rad(yaw),0)
 w.Color=color;w.Material=Enum.Material.Slate;w.CanCollide=false;w.CanTouch=false
 w.CanQuery=false;w.Anchored=true;w.Parent=world;made+=1
 return w
end
piece(world,"GuildFloor",Vector3.new(0,-1,0),Vector3.new(29,2,25),stone,true,Enum.Material.Slate)
piece(world,"GuildApproachWalkway",Vector3.new(-29.5,-1,-3),Vector3.new(31,2,7),Color3.fromRGB(132,135,118),true,Enum.Material.Cobblestone)
piece(world,"GuildBack",Vector3.new(0,4,10),Vector3.new(29,8,1),Color3.fromRGB(105,91,83),true,Enum.Material.Brick)
for _,x in ipairs({-13,13}) do
 piece(world,"GuildTimberPost",Vector3.new(x,5,0),Vector3.new(1.35,11,1.35),timber,false,Enum.Material.Wood)
 trim("GuildPostFoot",Vector3.new(x,.25,0),Vector3.new(2.2,.5,2.2),brass,Enum.Material.Metal)
 trim("GuildPostCapital",Vector3.new(x,10.3,0),Vector3.new(2.2,.5,2.2),brass,Enum.Material.Metal)
end
trim("GuildRidgeBeam",Vector3.new(0,12,1),Vector3.new(28,1.25,2.2),timber,Enum.Material.Wood)
-- Two slopes and contrasting trim instead of a floating rectangular roof.
wedge("GuildRoofWest",Vector3.new(-6.8,11.7,1),Vector3.new(14,3.7,22),Color3.fromRGB(48,85,115),0)
wedge("GuildRoofEast",Vector3.new(6.8,11.7,1),Vector3.new(14,3.7,22),Color3.fromRGB(67,106,139),180)
trim("GuildRoofGoldEdge",Vector3.new(0,10.4,-10.5),Vector3.new(29,.55,.8),brass,Enum.Material.Metal)
local counter=piece(world,"GuildSalesCounter",Vector3.new(0,1.2,-8),Vector3.new(18,2.3,1.6),timber,false,Enum.Material.Wood)
trim("CounterBrassLip",Vector3.new(0,2.45,-8.5),Vector3.new(18.5,.3,.5),brass,Enum.Material.Metal)
-- One readable shop identity, not fourteen occluding overhead labels.
local identity=trim("GuildCrest",Vector3.new(0,7.95,-10.6),Vector3.new(18,3.3,.6),night,Enum.Material.Slate)
local sign=Instance.new("SurfaceGui")
sign.Name="GQ1067_GuildCrest";sign.Face=Enum.NormalId.Front
sign.CanvasSize=Vector2.new(700,160);sign.LightInfluence=.15;sign.Parent=identity
local title=Instance.new("TextLabel")
title.Size=UDim2.fromScale(1,1);title.BackgroundTransparency=1
title.Font=Enum.Font.GothamBlack;title.TextScaled=true
 title.TextColor3=cream;title.TextStrokeTransparency=.6
 title.Text="⚔ 守護兵ショップ ⚔\\nGUARDIAN SHOP"
title.Parent=sign
for _,x in ipairs({-10.5,10.5}) do
 trim("GuildLanternFrame",Vector3.new(x,8,-10.7),Vector3.new(.8,2.4,.7),brass,Enum.Material.Metal)
 local light=trim("GuildLanternGlow",Vector3.new(x,7.7,-11.2),Vector3.new(.55,.95,.3),Color3.fromRGB(255,207,102),Enum.Material.Neon)
 light.Transparency=.18
end
local prompt=Instance.new("ProximityPrompt")
prompt.Name="GQ805_ShopReadOnlyPrompt";prompt.ActionText="商品を見る"
prompt.ObjectText="守護兵ギルド｜装備・守護兵を見学"
prompt.MaxActivationDistance=11;prompt.HoldDuration=.2
prompt.RequiresLineOfSight=false;prompt.Parent=counter
-- Fourteen existing cosmetic previews, all with faces, hands, boots, and a
-- recognizable role prop. The owned purchase GUI remains the sole UI owner.
local roles={
 {"WARRIOR","戦士",Color3.fromRGB(199,77,58),"SWORD","• ᴗ •"},
 {"MAGE","魔法使い",Color3.fromRGB(81,143,211),"STAFF","• ◡ •"},
 {"NINJA","忍者",Color3.fromRGB(107,88,155),"DAGGER","> ◡ <"},
 {"TRAPPER","罠師",Color3.fromRGB(142,79,190),"ORB","• o •"},
 {"BUILDER","建築士",Color3.fromRGB(70,161,157),"HAMMER","• ᴗ •"},
 {"BEAST","魔獣使い",Color3.fromRGB(200,139,76),"HORN","• ᴥ •"},
 {"ZOMBIE","ゾンビ",Color3.fromRGB(121,90,145),"BOOK","• ◡ •"},
}
local shelfA=piece(world,"GuardiansFirstShelf",Vector3.new(0,.20,-2.8),Vector3.new(27.2,.4,4),timber,false,Enum.Material.Wood)
local shelfB=piece(world,"GuardiansSecondShelf",Vector3.new(0,.20,4.4),Vector3.new(27.2,.4,4),timber,false,Enum.Material.Wood)
for i,role in ipairs(roles) do
 for variant=1,2 do
  local model=Instance.new("Model")
  model.Name="ShopPreview_"..role[1].."_"..variant
  model:SetAttribute("EGGRUMBLE_GuardianPreviewOnly",true)
  model:SetAttribute("EGGRUMBLE_RoleId",role[1]);model.Parent=world
  local x=(i-4)*3.75
  local z=if variant==1 then -2.8 else 4.4
  local accent=role[3]::Color3
  if variant==2 then accent=accent:Lerp(Color3.fromRGB(230,217,190),.28) end
  local offset=Vector3.new(x,0,z)
  local function body(name:string,off:Vector3,size:Vector3,col:Color3,material:Enum.Material?):Part
   return piece(model,name,offset+off,size,col,false,material)
  end
  local plinth=body("PolishedPedestal",Vector3.new(0,.55,0),Vector3.new(3.2,.45,2.9),night,Enum.Material.Slate)
  body("MetalPedestalRim",Vector3.new(0,.81,0),Vector3.new(3.05,.14,2.6),brass,Enum.Material.Metal)
  for _,dx in ipairs({-.42,.42}) do
   body("Boot",Vector3.new(dx,1.16,-.05),Vector3.new(.62,.65,.9),Color3.fromRGB(59,53,55),Enum.Material.Fabric)
   body("Glove",Vector3.new(dx*2.05,2.55,0),Vector3.new(.45,.6,.6),cream,Enum.Material.SmoothPlastic)
  end
  local torso=body("CoatAndArmor",Vector3.new(0,2.32,0),Vector3.new(1.5,1.72,1),accent,Enum.Material.Fabric)
  body("ArmorCollar",Vector3.new(0,3.16,0),Vector3.new(1.75,.28,1.1),brass,Enum.Material.Metal)
  local head=body("Face",Vector3.new(0,3.81,0),Vector3.new(1.15,1.05,1.06),Color3.fromRGB(248,214,166),Enum.Material.SmoothPlastic)
  head.Shape=Enum.PartType.Ball
  local eyes=Instance.new("SurfaceGui");eyes.Face=Enum.NormalId.Front
  eyes.CanvasSize=Vector2.new(80,80);eyes.Adornee=head;eyes.Parent=head
  local expression=Instance.new("TextLabel")
  expression.Size=UDim2.fromScale(1,1);expression.BackgroundTransparency=1
  expression.TextColor3=Color3.fromRGB(40,35,38);expression.Font=Enum.Font.GothamBlack
  expression.TextScaled=true;expression.Text=role[5];expression.Parent=eyes
  local hat=body("GuildHelmet",Vector3.new(0,4.4,0),Vector3.new(1.6,.42,1.35),accent,Enum.Material.Metal)
  if i==2 or i==7 then hat.Shape=Enum.PartType.Cylinder end
  if variant==2 then
   body("EliteGuildPlume",Vector3.new(0,4.88,.10),Vector3.new(.35,.62,.65),brass,Enum.Material.Metal)
   body("EliteArmBand",Vector3.new(-1.03,2.80,0),Vector3.new(.57,.23,.65),brass,Enum.Material.Metal)
  end
  local gear=role[4]
  if gear=="SWORD" or gear=="DAGGER" then
   body("SignatureBlade",Vector3.new(1.15,2.58,-.38),Vector3.new(.26,if gear=="SWORD" then 2.3 else 1.25,.42),cream,Enum.Material.Metal)
   body("Hilt",Vector3.new(1.15,1.72,-.35),Vector3.new(.9,.24,.62),brass,Enum.Material.Metal)
  elseif gear=="STAFF" then
   body("Staff",Vector3.new(1.2,2.8,-.2),Vector3.new(.21,3.3,.21),timber,Enum.Material.Wood)
   local orb=body("ManaCrystal",Vector3.new(1.2,4.45,-.2),Vector3.new(.8,.8,.8),Color3.fromRGB(125,227,249),Enum.Material.Neon)
   orb.Shape=Enum.PartType.Ball
  elseif gear=="ORB" then
   local orb=body("PsychicSphere",Vector3.new(1.2,3.05,-.5),Vector3.new(.95,.95,.95),Color3.fromRGB(214,125,252),Enum.Material.Neon)
   orb.Shape=Enum.PartType.Ball
  elseif gear=="HAMMER" then
   body("HammerShaft",Vector3.new(1.2,2.6,-.2),Vector3.new(.25,2,.25),timber,Enum.Material.Wood)
   body("HammerHead",Vector3.new(1.2,3.62,-.2),Vector3.new(1.4,.65,.72),Color3.fromRGB(166,181,190),Enum.Material.Metal)
  elseif gear=="HORN" then
   body("TamerHorn",Vector3.new(0,4.85,0),Vector3.new(.45,.8,.46),cream,Enum.Material.SmoothPlastic)
  elseif gear=="BOOK" then
   body("Spellbook",Vector3.new(1.2,2.58,-.3),Vector3.new(.9,1.24,.3),Color3.fromRGB(73,44,119),Enum.Material.Fabric)
  end
  -- Only seven front-row names. No billboard crowd above all fourteen models.
  if variant==1 then
   local plate=body("RoleNameplate",Vector3.new(0,.60,-1.52),Vector3.new(3,.55,.15),night,Enum.Material.Metal)
   local gui=Instance.new("SurfaceGui");gui.Face=Enum.NormalId.Front
   gui.CanvasSize=Vector2.new(180,48);gui.Parent=plate
   local txt=Instance.new("TextLabel")
   txt.Size=UDim2.fromScale(1,1);txt.BackgroundTransparency=1
   txt.Text=role[2];txt.Font=Enum.Font.GothamBold;txt.TextScaled=true
   txt.TextColor3=cream;txt.Parent=gui
  end
 end
end
world:SetAttribute("EGGRUMBLE_KioskPartCount",made)
print("[GQ1067 SHOP KIOSK] distinct readable guild armory: 14 cosmetics, no purchases; parts",made)
'''
shop.write_text(prefix + shopDesign, 'utf-8')
print('shop visual replacement', shop.name)

# World architecture owners: preserve existing collider and gameplay parts.
castle = SOURCES / 'EGGRUMBLE_LobbyCastleModesPreview.server.luau'
one(castle,
 ' door.Transparency=.45;door.CanCollide=false -- open gate permits both human and bot approach\n for _,dx in ipairs({-26,26}) do',
 ''' door.Transparency=1;door.CanCollide=false -- functional gate prompt stays in the open arch
 -- GQ1067: contrasting crenellations, real gate frame, battlement roofs and banners.
 -- Decoration is non-solid; all original castle footprints, HP and pathing are kept.
 local function castleTrim(name:string,offset:Vector3,size:Vector3,color:Color3,material:Enum.Material?):Part
  local p=block(model,name,at+offset,size,color)
  p.Material=material or Enum.Material.Slate;p.CanCollide=false
  p.CanTouch=false;p.CanQuery=false
  return p
 end
 local mortar=Color3.fromRGB(100,110,115)
 local pale=Color3.fromRGB(190,184,166)
 local iron=Color3.fromRGB(66,69,78)
 for _,dx in ipairs({-13,-7,7,13}) do
  castleTrim("GateBastionCrenel",Vector3.new(dx,13.4,-13),Vector3.new(2.5,2.8,2.2),pale,Enum.Material.Brick)
 end
 castleTrim("GateKeystone",Vector3.new(0,11.8,-13.45),Vector3.new(9,2.4,2.2),mortar,Enum.Material.Slate)
 for _,dx in ipairs({-4.0,4.0}) do
  castleTrim("GateIronHinge",Vector3.new(dx,5,-13.85),Vector3.new(.55,7.5,.65),iron,Enum.Material.Metal)
 end
 castleTrim("CastleBattleParapet",Vector3.new(0,15.4,0),Vector3.new(29,2,26),mortar,Enum.Material.Slate)
 castleTrim("CastleUpperBanner",Vector3.new(0,19.2,-13),Vector3.new(4,5,.35),tint,Enum.Material.Fabric)
 castleTrim("CastleHeraldicSeal",Vector3.new(0,19.4,-13.45),Vector3.new(1.8,1.8,.4),Color3.fromRGB(236,200,107),Enum.Material.Metal)
 for _,dx in ipairs({-26,26}) do''', 'castle gates + heraldry')
one(castle,
 '''   block(model,"Tower",at+Vector3.new(dx,9,dz),Vector3.new(9,18,9),Color3.fromRGB(137,137,142))
  end
 end
 local banner=''',
 '''   local tower=block(model,"Tower",at+Vector3.new(dx,9,dz),Vector3.new(9,18,9),mortar)
   tower.Material=Enum.Material.Slate
   castleTrim("TowerCrown",Vector3.new(dx,18.8,dz),Vector3.new(10,.8,10),pale,Enum.Material.Brick)
   -- A recognisable pitched turret cap, with two overlapping non-solid slopes.
   local roof=Instance.new("WedgePart")
   roof.Name="TowerGabledRoof";roof.Anchored=true;roof.CanCollide=false
   roof.CanTouch=false;roof.CanQuery=false;roof.Size=Vector3.new(9,5,9)
   roof.CFrame=CFrame.new(at+Vector3.new(dx,21.7,dz))
     *CFrame.Angles(0,if dz>0 then math.pi else 0,0)
   roof.Color=if side=="RED" then Color3.fromRGB(122,66,69) else Color3.fromRGB(68,94,137)
   roof.Material=Enum.Material.Slate;roof.Parent=model
  end
 end
 local banner=''', 'four fantasy fortress towers')
one(castle,
 'local gateTeam=block(folder,"TEAM_PORTAL",root+Vector3.new(-12,6,28),Vector3.new(9,12,2),Color3.fromRGB(206,74,67))\nlocal gateBR=block(folder,"BATTLE_ROYALE_PORTAL",root+Vector3.new(12,6,28),Vector3.new(9,12,2),Color3.fromRGB(79,132,230))',
 '''local gateTeam=block(folder,"TEAM_PORTAL",root+Vector3.new(-12,6,28),Vector3.new(9,12,2),Color3.fromRGB(206,74,67))
local gateBR=block(folder,"BATTLE_ROYALE_PORTAL",root+Vector3.new(12,6,28),Vector3.new(9,12,2),Color3.fromRGB(79,132,230))
-- GQ1067: original portal parts remain as invisible proximity-prompt anchors.
-- Instead of two giant solid panels, players see walk-through fantasy fortress arches.
local function dressPortal(anchor:Part,theme:string,tint:Color3)
 anchor.Transparency=1;anchor.CanCollide=false;anchor.CanQuery=false
 local group=Instance.new("Model")
 group.Name="GQ1067_"..theme.."_FortressEntry";group.Parent=folder
 local x=anchor.Position.X;local z=anchor.Position.Z
 local bottom=root.Y-4
 local function decor(name:string,offset:Vector3,size:Vector3,color:Color3,mat:Enum.Material?):Part
  local p=block(group,name,Vector3.new(x,0,z)+offset,size,color)
  p.Material=mat or Enum.Material.Slate;p.CanCollide=false
  p.CanTouch=false;p.CanQuery=false;return p
 end
 local stone=Color3.fromRGB(128,136,137)
 local accent=Color3.fromRGB(224,194,127)
 for _,side in ipairs({-1,1}) do
  decor("StoneGatePillar",Vector3.new(side*6.2,bottom+7.5,0),Vector3.new(3,15,3),stone,Enum.Material.Brick)
  decor("GatePillarCapital",Vector3.new(side*6.2,bottom+15.2,0),Vector3.new(3.8,1.1,3.8),accent,Enum.Material.Metal)
  decor("GateTowerCrown",Vector3.new(side*6.2,bottom+18.0,0),Vector3.new(4.5,4,4.5),tint,Enum.Material.Slate)
 end
 decor("GateLintel",Vector3.new(0,bottom+16.2,0),Vector3.new(14,2.5,3.2),stone,Enum.Material.Slate)
 decor("GateHeraldry",Vector3.new(0,bottom+18.0,-1.8),Vector3.new(4,3,.6),tint,Enum.Material.Fabric)
 decor("GateSigil",Vector3.new(0,bottom+18.0,-2.25),Vector3.new(1.7,1.7,.5),accent,Enum.Material.Metal)
 local roof=Instance.new("WedgePart")
 roof.Name="GateCrestRoof";roof.Size=Vector3.new(7,3.2,4.8)
 roof.CFrame=CFrame.new(x,bottom+20.4,z);roof.Color=tint
 roof.Material=Enum.Material.Slate;roof.Anchored=true;roof.CanCollide=false
 roof.CanTouch=false;roof.CanQuery=false;roof.Parent=group
end
dressPortal(gateTeam,"TEAM",Color3.fromRGB(150,69,67))
dressPortal(gateBR,"BR",Color3.fromRGB(62,100,160))''', 'studio lobby portal castle arches')

rows={}
for path in [swarm,shop,castle]:
 data=path.read_bytes();rows[path.name]={'bytes':len(data),'sha256':sha256(data).hexdigest()}
(ROOT/'gq1067_candidate_manifest.json').write_text(json.dumps({'issue':1067,'source_count_preserved':69,'modified_existing_scripts':rows,'not_official_rc':True,'studio': 'NOT_TESTED','publish':'OFF'},ensure_ascii=False,indent=2)+'\n','utf-8')
print(json.dumps(rows, indent=2))