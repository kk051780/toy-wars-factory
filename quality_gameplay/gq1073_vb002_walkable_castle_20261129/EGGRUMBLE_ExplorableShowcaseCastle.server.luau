--!strict
-- EGGRUMBLE VB-002: one truly explorable reference fortress per match world.
-- Studio-only visual/traversal layer. No changes to HP, castle rules, stores, remotes or battle authority.
local Players=game:GetService("Players")
local RunService=game:GetService("RunService")
local TweenService=game:GetService("TweenService")
if not RunService:IsStudio() then return end

local PALETTE={
 stone=Color3.fromRGB(190,184,167), chalk=Color3.fromRGB(226,215,189), shadow=Color3.fromRGB(92,102,109),
 dark=Color3.fromRGB(38,54,74), wood=Color3.fromRGB(103,67,47), walnut=Color3.fromRGB(64,46,39),
 brass=Color3.fromRGB(226,181,87), glass=Color3.fromRGB(61,110,144), rug=Color3.fromRGB(131,54,70),
 foliage=Color3.fromRGB(62,101,71), light=Color3.fromRGB(255,203,116), slate=Color3.fromRGB(62,69,83),
}
local M=Enum.Material
local totalParts=0
local function p(parent:Instance,name:string,at:Vector3,size:Vector3,color:Color3,mat:Enum.Material,solid:boolean?,className:string?,orientation:CFrame?):BasePart
 local obj=Instance.new(className or "Part")::BasePart
 obj.Name=name; obj.Anchored=true;obj.Size=size
 obj.CFrame=CFrame.new(at)*(orientation or CFrame.new())
 obj.Color=color;obj.Material=mat
 obj.CanCollide=(solid~=false);obj.CanTouch=false;obj.CanQuery=(solid~=false)
 obj.CastShadow=(mat~=M.Neon and mat~=M.Glass)
 obj.Parent=parent
 totalParts+=1
 return obj
end
local function light(part:BasePart,brightness:number,range:number)
 local l=Instance.new("PointLight")
 l.Color=PALETTE.light;l.Range=range;l.Brightness=brightness
 l.Shadows=false;l.Parent=part
end
local function glyph(board:BasePart,labelText:string)
 local gui=Instance.new("SurfaceGui")
 gui.Name="VB002_Sign";gui.Face=Enum.NormalId.Front;gui.CanvasSize=Vector2.new(512,144)
 gui.LightInfluence=.25;gui.Parent=board
 local label=Instance.new("TextLabel")
 label.Size=UDim2.fromScale(1,1);label.BackgroundTransparency=1
 label.Text=labelText;label.TextScaled=true;label.Font=Enum.Font.GothamBold
 label.TextColor3=PALETTE.chalk;label.TextStrokeColor3=PALETTE.dark
 label.TextStrokeTransparency=.25;label.Parent=gui
end
local function lamp(model:Instance,at:Vector3)
 p(model,"SconceBracket",at,Vector3.new(.24,.3,1.1),PALETTE.walnut,M.Metal,false)
 local flame=p(model,"WarmLantern",at+Vector3.new(0,.38,-.25),Vector3.new(.7,1.1,.7),PALETTE.light,M.Neon,false)
 light(flame,1.2,18)
end
local function decorBar(model:Instance,origin:Vector3,offset:Vector3,size:Vector3,color:Color3,mat:Enum.Material,rot:CFrame?)
 return p(model,"ArchitecturalTrim",origin+offset,size,color,mat,false,nil,rot)
end

local function build(model:Model,origin:Vector3,theme:Color3, isTour:boolean)
 if model:GetAttribute("VB002_ExplorableBuilt")==true then return end
 model:SetAttribute("VB002_ExplorableBuilt",true)
 local art=Instance.new("Model")
 art.Name="VB002_ExplorableRoyalFortress";art.Parent=model
 art:SetAttribute("Design","FULL-WALLS_GATE_GREAT-HALL_UPPER-FLOOR_TWO-STAIRWAYS_FOUR-LOOKOUTS")
 local startCount=totalParts
 local function a(name:string,off:Vector3,size:Vector3,col:Color3,mat:Enum.Material,solid:boolean?,shape:string?,rot:CFrame?):BasePart
  return p(art,name,origin+off,size,col,mat,solid,shape,rot)
 end
 -- Reuse the real game gate and objectives. Only hide the four solid placeholder towers;
 -- they remain in-place for source ownership and exact original castle-model identity.
 for _,v in ipairs(model:GetChildren()) do
  if v:IsA("BasePart") then
   if v.Name=="Tower" then v.Transparency=1;v.CanCollide=false;v.CanQuery=false
   elseif v.Name=="CastleBattleParapet" or v.Name=="TowerGabledRoof" then
    v.Transparency=1
   elseif v.Name=="CastleFrontLeft" or v.Name=="CastleFrontRight" or v.Name=="CastleSideLeft"
    or v.Name=="CastleSideRight" or v.Name=="CastleBackWall" then
    v.Color=PALETTE.stone;v.Material=M.Limestone
   elseif v.Name=="SiegeGate" then v.Transparency=1;v.CanCollide=false end
  end
 end
 -- The prior fifty-part outdoor pass keeps its vegetation, stone skin and hall accents,
 -- but its oversized dummy turret caps must not intersect this actual walkable shell.
 for _,child in ipairs(model:GetDescendants()) do
  if child:IsA("BasePart") and (child.Name:match("^VB001_TowerRoof_")
   or child.Name:match("^VB001_TowerLantern_") or child.Name:match("^VB001_TowerCornice_")
   or child.Name=="VB001_HighKeep" or child.Name:match("^VB001_KeepRoof_")
   or child.Name=="VB001_KeepFinial") then
   child.Transparency=1;child.CanCollide=false;child.CanQuery=false
  end
 end
 -- Floor and drawbridge connect existing functional approach without changing its collision.
 a("OuterCobblestoneCourt",Vector3.new(0,-.35,0),Vector3.new(70,.24,70),Color3.fromRGB(146,141,123),M.Cobblestone,true)
 a("CentralProcession",Vector3.new(0,-.17,-19),Vector3.new(9,.1,32),Color3.fromRGB(181,167,140),M.Cobblestone,false)
 for _,side in ipairs({-1,1}) do
  for i=0,7 do
   a("CourtyardPaver",Vector3.new(side*(11+i*2.65),-.14,-18),Vector3.new(1.9,.12,8),PALETTE.chalk,M.Limestone,false)
  end
 end
 -- A continuous OUTER curtain: there are no missing segments between the four corner towers.
 for _,side in ipairs({-1,1}) do
  a("OuterCurtainSide",Vector3.new(side*26.1,5.7,0),Vector3.new(1.5,11.7,44),PALETTE.stone,M.Brick,true)
  a("OuterCurtainRear",Vector3.new(side*10.8,5.7,26.1),Vector3.new(22,11.7,1.5),PALETTE.stone,M.Brick,true)
  a("OuterCurtainFront",Vector3.new(side*14,5.7,-26.1),Vector3.new(15.6,11.7,1.5),PALETTE.stone,M.Brick,true)
  a("FrontArchPier",Vector3.new(side*6.2,5.4,-26.3),Vector3.new(1.55,11,2.6),PALETTE.chalk,M.Limestone,true)
  a("FrontGateShoulder",Vector3.new(side*4.1,10.65,-26.45),Vector3.new(4.3,2.1,2.9),PALETTE.chalk,M.Limestone,true)
  a("GildedGateRail",Vector3.new(side*5.45,5.4,-27.85),Vector3.new(.25,9,.3),PALETTE.brass,M.Metal,false)
 end
 a("OuterGateLintel",Vector3.new(0,12.75,-26.2),Vector3.new(15.3,2.55,3.3),PALETTE.stone,M.Limestone,true)
 a("OuterGateKeystone",Vector3.new(0,13.25,-28),Vector3.new(2.5,2.5,.55),PALETTE.brass,M.Metal,false)
 local crest=a("GateGrandCrest",Vector3.new(0,15.1,-28),Vector3.new(9.4,2.8,.5),PALETTE.dark,M.Slate,false)
 glyph(crest,"ROYAL CASTLE  •  城門")
 -- The heavy door leaves visibly EXIST. Both default open; the interaction swings them closed/open.
 local doors:{BasePart}={}
 local hinges={-5.15,5.15}
 local opened=true
 local function doorCF(side:number,open:boolean):CFrame
  local hinge=origin+Vector3.new(side*5.15,4.6,-27.2)
  local yaw=if open then math.rad(86)*(-side) else 0
  return CFrame.new(hinge)*CFrame.Angles(0,yaw,0)*CFrame.new(-side*2.4,0,0)
 end
 for _,side in ipairs({-1,1}) do
  local door=p(art,"WorkingOakGateLeaf",(doorCF(side,true)).Position,Vector3.new(4.8,8.9,.48),PALETTE.wood,M.WoodPlanks,false)
  door.CFrame=doorCF(side,true)
  doors[if side==-1 then 1 else 2]=door
  for k=-1,1 do
   local band=p(art,"IronGateBrace",door.Position,Vector3.new(4.65,.27,.68),PALETTE.slate,M.Metal,false)
   band.CFrame=door.CFrame*CFrame.new(0,k*2.8,0)
   band.Anchored=false
   local weld=Instance.new("WeldConstraint")
   weld.Part0=door;weld.Part1=band;weld.Parent=door
  end
 end
 local promptPart=a("GateControlPedestal",Vector3.new(7,.25,-31),Vector3.new(1.9,1.2,1.9),PALETTE.brass,M.Metal,true)
 local prompt=Instance.new("ProximityPrompt")
 prompt.Name="VB002_OpenCloseGate";prompt.ObjectText="城門";prompt.ActionText="門を閉じる"
 prompt.MaxActivationDistance=12;prompt.HoldDuration=.15;prompt.RequiresLineOfSight=false;prompt.Parent=promptPart
 local gateBusy=false
 prompt.Triggered:Connect(function(_player:Player)
  if gateBusy then return end
  gateBusy=true;opened=not opened
  for i,door in ipairs(doors) do
   local side=if i==1 then -1 else 1
   TweenService:Create(door,TweenInfo.new(.8,Enum.EasingStyle.Cubic,Enum.EasingDirection.InOut),{CFrame=doorCF(side,opened)}):Play()
  end
  prompt.ActionText=if opened then "門を閉じる" else "門を開く"
  task.delay(.9,function() gateBusy=false end)
 end)
 -- Portcullis is VISIBLY raised above the 9-stud-high open passage.
 for j=-4,4 do
  a("RaisedPortcullisBar",Vector3.new(j*1.07,11,-27.35),Vector3.new(.19,3.2,.24),PALETTE.slate,M.Metal,false)
 end
 a("PortcullisTopRail",Vector3.new(0,12.25,-27.35),Vector3.new(10.2,.27,.4),PALETTE.slate,M.Metal,false)
 -- Traversable wall-walks, defensive crenellations and real continuous edges.
 for _,side in ipairs({-1,1}) do
  a("TraversableSideRampart",Vector3.new(side*24.25,11.7,0),Vector3.new(3.2,.55,42),PALETTE.chalk,M.Limestone,true)
  a("TraversableFrontRampart",Vector3.new(side*14,11.7,-24.5),Vector3.new(15.6,.55,3.1),PALETTE.chalk,M.Limestone,true)
  a("TraversableRearRampart",Vector3.new(side*10.8,11.7,24.5),Vector3.new(22,.55,3.1),PALETTE.chalk,M.Limestone,true)
  for k=-6,6 do
   a("OuterMerlon",Vector3.new(side*26.4,13.25,k*3.6),Vector3.new(1.8,2.6,2),PALETTE.chalk,M.Limestone,true)
  end
  for k=0,4 do
   a("FrontMerlon",Vector3.new(side*(8.2+k*3.7),13.25,-26.7),Vector3.new(2,2.6,1.75),PALETTE.chalk,M.Limestone,true)
   a("RearMerlon",Vector3.new(side*(2+k*5.5),13.25,26.7),Vector3.new(2.4,2.6,1.8),PALETTE.chalk,M.Limestone,true)
  end
 end
 -- Four HOLLOW gate/watch towers. Opening faces the inner bailey and the curved
 -- stair treads can actually be climbed, unlike a solid decorative grey block.
 for _,tx in ipairs({-26,26}) do
  for _,tz in ipairs({-26,26}) do
   local tag=tostring(tx).."_"..tostring(tz)
   local function tw(name:string,off:Vector3,size:Vector3,c:Color3,mat:Enum.Material,solid:boolean?,rot:CFrame?)
    return a(name..tag,Vector3.new(tx,0,tz)+off,size,c,mat,solid,nil,rot)
   end
   for _,sd in ipairs({-1,1}) do
    tw("TowerFrontBackWall",Vector3.new(0,9,sd*4.25),Vector3.new(9.6,18,1.2),PALETTE.chalk,M.Limestone,true)
   end
   local outward=if tx<0 then -1 else 1
   tw("TowerOuterWall",Vector3.new(outward*4.3,9,0),Vector3.new(1.2,18,8.8),PALETTE.chalk,M.Limestone,true)
   -- Inner wall has a true ground entrance and upper exit (not a visual black decal).
   tw("TowerEntryPillarA",Vector3.new(-outward*4.3,8.7,-3.8),Vector3.new(1.2,17.4,1.7),PALETTE.chalk,M.Limestone,true)
   tw("TowerEntryPillarB",Vector3.new(-outward*4.3,8.7,3.8),Vector3.new(1.2,17.4,1.7),PALETTE.chalk,M.Limestone,true)
   tw("TowerUpperLintel",Vector3.new(-outward*4.3,16.8,0),Vector3.new(1.2,2.4,5.9),PALETTE.chalk,M.Limestone,true)
   tw("TowerGround",Vector3.new(0,-.1,0),Vector3.new(8,.3,8),PALETTE.shadow,M.Cobblestone,true)
   local riser=.53
   for i=1,32 do
    local ang=math.rad(-95+(i-1)*30)
    local off=Vector3.new(math.cos(ang)*2.45,(i-.30)*riser,math.sin(ang)*2.45)
    tw("SpiralStep_"..i,off,Vector3.new(2.75,.35,1.9),PALETTE.wood,M.WoodPlanks,true,CFrame.Angles(0,-ang,0))
   end
   -- Four-sided platform with a central stair opening: no solid ceiling above the spiral.
   for _,edge in ipairs({-1,1}) do
    tw("LookoutDeckNorthSouth",Vector3.new(0,17.5,edge*3.32),Vector3.new(8.15,.45,1.55),PALETTE.chalk,M.Limestone,true)
    tw("LookoutDeckEastWest",Vector3.new(edge*3.32,17.5,0),Vector3.new(1.55,.45,5.5),PALETTE.chalk,M.Limestone,true)
   end
   for _,side in ipairs({-1,1}) do
    tw("TowerParapetX",Vector3.new(side*4.28,19,0),Vector3.new(.85,2.4,8.8),PALETTE.stone,M.Limestone,true)
    tw("TowerParapetZ",Vector3.new(0,19,side*4.28),Vector3.new(8.8,2.4,.85),PALETTE.stone,M.Limestone,true)
   end
   local window=tw("DeepArrowSlit",Vector3.new(0,9,-4.92),Vector3.new(1.25,3.6,.28),PALETTE.glass,M.Glass,false)
   tw("ArrowSlitMullion",Vector3.new(0,9,-5.12),Vector3.new(.18,3.8,.19),PALETTE.brass,M.Metal,false)
   for _,sx in ipairs({-1,1}) do for _,sz in ipairs({-1,1}) do
    tw("TowerRoofSupport",Vector3.new(sx*3.65,20.5,sz*3.65),Vector3.new(.65,5.8,.65),PALETTE.chalk,M.Limestone,true)
   end end
   for _,slope in ipairs({-1,1}) do
    a("WatchtowerGabledRoof_"..tag.."_"..slope,Vector3.new(tx,25.9,tz+slope*2.85),Vector3.new(11.4,5.5,5.75),
     if theme.R>theme.B then PALETTE.rug else PALETTE.dark,M.Slate,false,"WedgePart",
     CFrame.Angles(0,if slope==-1 then 0 else math.pi,0))
   end
   tw("TowerFinial",Vector3.new(0,30.0,0),Vector3.new(.9,1.6,.9),PALETTE.brass,M.Metal,false)
  end
 end
 -- Internal KEEP: threshold, readable Great Hall, and a walkable SECOND FLOOR.
 -- Existing lobby/match castle core, egg vault and objectives are retained.
 a("InnerKeepThreshold",Vector3.new(0,-.19,-14),Vector3.new(10,.25,3.5),PALETTE.chalk,M.Limestone,true)
 a("GreatHallRunner",Vector3.new(0,-.065,-1),Vector3.new(5.5,.1,20),PALETTE.rug,M.Fabric,false)
 for _,side in ipairs({-1,1}) do
  a("GreatHallColumn",Vector3.new(side*11.7,4,-4),Vector3.new(1.6,8,1.6),PALETTE.stone,M.Limestone,true)
  a("GreatHallColumn",Vector3.new(side*11.7,4,7),Vector3.new(1.6,8,1.6),PALETTE.stone,M.Limestone,true)
  a("GreatHallColumnCapital",Vector3.new(side*11.7,8.35,7),Vector3.new(2.4,.6,2.4),PALETTE.brass,M.Metal,false)
  a("GreatHallBench",Vector3.new(side*7.3,.8,1.3),Vector3.new(2.1,1,6.8),PALETTE.wood,M.WoodPlanks,true)
  a("HallBanner",Vector3.new(side*14,6,-3.5),Vector3.new(.25,4.6,4.1),theme,M.Fabric,false)
  local l=a("WallLantern",Vector3.new(side*13.6,5.8,6.8),Vector3.new(.8,1.2,.8),PALETTE.light,M.Neon,false)
  light(l,1,16)
 end
 a("FeastTable",Vector3.new(-7,1.15,-4.3),Vector3.new(4.2,.5,3.3),PALETTE.wood,M.WoodPlanks,true)
 for _,side in ipairs({-1,1}) do
  a("FeastTableLeg",Vector3.new(-7+side*1.55,.5,-4.3),Vector3.new(.4,1,.4),PALETTE.walnut,M.WoodPlanks,true)
 end
 -- Dedicated armory near the left wall, clear of the central entrance lane.
 for i=1,3 do
  a("ArmoryShield",Vector3.new(-13,3,-8+i*3.3),Vector3.new(.35,2,1.55),if i==2 then theme else PALETTE.brass,M.Metal,false)
  a("ArmorySword",Vector3.new(-12.7,4.15,-8+i*3.3),Vector3.new(.28,2.1,.23),PALETTE.chalk,M.Metal,false)
 end
 local banner=a("HeraldicBackWall",Vector3.new(0,6.3,12),Vector3.new(7,5,.28),theme,M.Fabric,false)
 glyph(banner,"GREAT HALL  •  大広間")
 -- Open lightwell between side galleries; stairs inside the right side are functional.
 for _,side in ipairs({-1,1}) do
  a("SecondFloorSideGallery",Vector3.new(side*10.35,7.30,0),Vector3.new(7.3,.54,24),PALETTE.wood,M.WoodPlanks,true)
  if side<0 then
   a("GalleryBalustrade",Vector3.new(side*6.65,8.6,0),Vector3.new(.3,2.1,20),PALETTE.brass,M.Metal,true)
  else
   -- Gap at the far end of the right rail is the true upstairs stair exit.
   a("GalleryBalustradeFront",Vector3.new(6.65,8.6,-4.7),Vector3.new(.3,2.1,10.6),PALETTE.brass,M.Metal,true)
   a("GalleryBalustradeMid",Vector3.new(6.65,8.6,3.1),Vector3.new(.3,2.1,4.3),PALETTE.brass,M.Metal,true)
  end
 end
 -- Split the rear bridge to leave a real stairwell (no hidden ceiling above
 -- the upper treads). The FRONT bridge remains the cross-gallery connector.
 a("SecondFloorBackBridgeWest",Vector3.new(-6.5,7.30,10),Vector3.new(11.5,.54,5.1),PALETTE.wood,M.WoodPlanks,true)
 a("SecondFloorBackBridgeEast",Vector3.new(9.5,7.30,10),Vector3.new(5.0,.54,5.1),PALETTE.wood,M.WoodPlanks,true)
 a("SecondFloorFrontBridge",Vector3.new(0,7.30,-10),Vector3.new(24,.54,4.1),PALETTE.wood,M.WoodPlanks,true)
 -- The staircase runs up the uncovered CENTRAL lightwell, not underneath a
 -- solid gallery. Last riser meets the second-floor landing at the right side.
 for step=1,11 do
  local y=.15+(step-.5)*.64
  local z=-10.6+(step-.5)*1.82
  a("FunctionalGrandStair_"..step,Vector3.new(4.65,y,z),Vector3.new(3.65,.44,1.85),PALETTE.chalk,M.Limestone,true)
  a("StairTreadBrassNose",Vector3.new(4.65,y+.25,z-.76),Vector3.new(3.75,.09,.16),PALETTE.brass,M.Metal,false)
 end
 a("RealSecondFloorLanding",Vector3.new(6.75,7.30,9.95),Vector3.new(4.35,.54,3.4),PALETTE.chalk,M.Limestone,true)
 -- Upstairs has purpose-built rooms: archives, strategy table, treasury and windows.
 for i=1,4 do
  a("RoyalLibraryShelf",Vector3.new(-12.6,9.4,-10+i*4.2),Vector3.new(.95,3.1,2.5),PALETTE.walnut,M.WoodPlanks,true)
  for j=1,3 do
   a("RoyalLibraryBooks",Vector3.new(-12.06,8.1+j*.68,-10+i*4.2),Vector3.new(.20,.42,2.0),if j==2 then PALETTE.rug else PALETTE.brass,M.SmoothPlastic,false)
  end
 end
 a("WarRoomMapTable",Vector3.new(-9.8,8.25,8.6),Vector3.new(4,.65,3.4),PALETTE.wood,M.WoodPlanks,true)
 a("WarRoomMap",Vector3.new(-9.8,8.61,8.6),Vector3.new(3.4,.08,2.8),Color3.fromRGB(181,176,126),M.SmoothPlastic,false)
 a("TreasuryChest",Vector3.new(10.2,8.05,-7.1),Vector3.new(3.1,1.4,1.6),PALETTE.wood,M.WoodPlanks,true)
 a("TreasuryLock",Vector3.new(10.2,8.6,-8.1),Vector3.new(.5,.58,.28),PALETTE.brass,M.Metal,false)
 for _,side in ipairs({-1,1}) do
  for _,z in ipairs({-7,4,10}) do
   a("UpperWindowReveal",Vector3.new(side*14.1,10.2,z),Vector3.new(.3,3,2),PALETTE.brass,M.Metal,false)
   a("UpperStainedGlass",Vector3.new(side*14.31,10.2,z),Vector3.new(.2,2.55,1.6),PALETTE.glass,M.Glass,false)
  end
 end
 -- Accessible exterior stair from the bailey to the keep rooftop: a second route.
 for step=1,22 do
  local z=-11+(step-.5)*.99
  local y=.06+(step-.5)*.684
  a("OuterRoofAccessStair_"..step,Vector3.new(18.6,y,z),Vector3.new(4.0,.5,1.06),PALETTE.chalk,M.Limestone,true)
 end
 a("RooftopBridge",Vector3.new(16.6,15.15,10.6),Vector3.new(5.4,.46,4.6),PALETTE.chalk,M.Limestone,true)
 a("RooftopFlagstone",Vector3.new(0,15.18,0),Vector3.new(29.2,.33,26),PALETTE.stone,M.Cobblestone,true)
 for _,side in ipairs({-1,1}) do
  for z=-10,10,4 do
   a("KeepRoofCrenel",Vector3.new(side*14.4,16.75,z),Vector3.new(2,2.8,2.5),PALETTE.chalk,M.Limestone,true)
  end
  for x=-10,10,4 do
   a("KeepGableCrenel",Vector3.new(x,16.75,side*12.6),Vector3.new(2.6,2.8,1.6),PALETTE.chalk,M.Limestone,true)
  end
 end
 a("RooftopObservationPavilion",Vector3.new(0,16.5,5),Vector3.new(7,2.4,4.5),PALETTE.dark,M.Slate,true)
 a("PavilionCanopy",Vector3.new(0,21,5),Vector3.new(12,1,8),if theme.R>theme.B then PALETTE.rug else PALETTE.dark,M.Slate,false)
 for _,side in ipairs({-1,1}) do
  a("PavilionPillar",Vector3.new(side*5,18.5,5),Vector3.new(1,5,1),PALETTE.chalk,M.Limestone,true)
 end
 local roofSign=a("RooftopSign",Vector3.new(0,19.9,-1.0),Vector3.new(7,2,.45),PALETTE.dark,M.Slate,false)
 glyph(roofSign,"ROOFTOP  •  天守")
 -- A safe local demo uses two teleport points; live match castles do not receive these.
 if isTour then
  local exitPad=a("ReturnToLobby",Vector3.new(-1,.4,9.7),Vector3.new(3.5,.3,3.5),PALETTE.brass,M.Neon,true)
  local exitPrompt=Instance.new("ProximityPrompt")
  exitPrompt.ActionText="ロビーへ戻る";exitPrompt.ObjectText="城内出口";exitPrompt.MaxActivationDistance=10
  exitPrompt.RequiresLineOfSight=false;exitPrompt.Parent=exitPad
  exitPrompt.Triggered:Connect(function(plr:Player)
   local ch=plr.Character;if not ch then return end
   local src=workspace:FindFirstChild("GQ646_LOBBY_NEUTRAL_SPAWN",true)
   if src and src:IsA("BasePart") then ch:PivotTo(CFrame.new(src.Position+Vector3.new(0,5,0))) end
  end)
 end
 art:SetAttribute("VB002_NewParts",totalParts-startCount)
 art:SetAttribute("VB002_GateInitiallyOpen",true)
 art:SetAttribute("VB002_WalkableUpperGallery",true)
 art:SetAttribute("VB002_WalkableTowerSpiralSteps",32)
 art:SetAttribute("VB002_StudioVerified",false)
 print("[VB002] fortress built",model:GetFullName(),"parts",totalParts-startCount)
end

local visitedWorlds:{[Instance]:boolean}={}
local function consider(model:Model)
 if model:GetAttribute("VB002_TourModel")==true then return end
 if not model.Name:match("^Castle_") then return end
 local parent=model.Parent
 if not parent or parent==workspace or visitedWorlds[parent] then return end
 task.spawn(function()
  local foundation=model:WaitForChild("StandardFoundation",8)
  local core=model:WaitForChild("StandardCore",8)
  local gate=model:WaitForChild("SiegeGate",8)
  if not (foundation and core and gate and foundation:IsA("BasePart")) then return end
  if visitedWorlds[parent] or not model.Parent then return end
  visitedWorlds[parent]=true
  task.wait(.65) -- allow the existing FieldArt to finish its visual-only pass
  if not model.Parent then return end
  local at=foundation.Position+Vector3.new(0,2,0)
  local c=if foundation.Color.R>foundation.Color.B then PALETTE.rug else Color3.fromRGB(72,116,176)
  build(model,at,c,false)
 end)
end
workspace.DescendantAdded:Connect(function(inst)
 if inst:IsA("Model") and inst.Name:match("^Castle_") then consider(inst) end
end)
for _,item in ipairs(workspace:GetDescendants()) do
 if item:IsA("Model") and item.Name:match("^Castle_") then consider(item) end
end

-- Immediate tour entrance in lobby, so Studio Play does not require queueing a match
-- to inspect the new physical castle, hall, stairs, gate and tower lookouts.
task.spawn(function()
 local spawn:BasePart?=nil
 for _=1,80 do
  local found=workspace:FindFirstChild("GQ646_LOBBY_NEUTRAL_SPAWN",true)
  if found and found:IsA("BasePart") then spawn=found;break end
  task.wait(.12)
 end
 if not spawn then return end
 local s=spawn::BasePart
 local root=s.Position+Vector3.new(0,2,27)
 local base=root+Vector3.new(0,-2,146)
 local tour=Instance.new("Model")
 tour.Name="VB002_RoyalCastle_VisitorTour";tour:SetAttribute("VB002_TourModel",true)
 tour.Parent=workspace
 local baseTile=p(tour,"TourStoneIsland",base+Vector3.new(0,-3.1,0),Vector3.new(78,5,78),Color3.fromRGB(124,132,116),M.Slate,true)
 p(tour,"StandardFoundation",base+Vector3.new(0,-2,0),Vector3.new(72,3,72),PALETTE.rug,M.Slate,true)
 p(tour,"StandardCore",base+Vector3.new(0,14,0),Vector3.new(30,2,27),PALETTE.stone,M.Limestone,true)
 for _,side in ipairs({-1,1}) do
  p(tour,"CastleSide",base+Vector3.new(side*15,6,0),Vector3.new(2,12,26),PALETTE.stone,M.Limestone,true)
  p(tour,"CastleFront",base+Vector3.new(side*10,6,-13),Vector3.new(10,12,2),PALETTE.stone,M.Limestone,true)
 end
 p(tour,"CastleBack",base+Vector3.new(0,6,13),Vector3.new(30,12,2),PALETTE.stone,M.Limestone,true)
 p(tour,"SiegeGate",base+Vector3.new(0,4,-13),Vector3.new(9,8,1.3),PALETTE.wood,M.WoodPlanks,false).Transparency=1
 for _,x in ipairs({-26,26}) do for _,z in ipairs({-26,26}) do
  p(tour,"Tower",base+Vector3.new(x,9,z),Vector3.new(9,18,9),PALETTE.stone,M.Slate,false).Transparency=1
 end end
 build(tour,base,PALETTE.rug,true)
 local entry=p(tour,"CastleTourTeleport",s.Position+Vector3.new(-20,-.2,0),Vector3.new(8,.45,8),PALETTE.brass,M.Neon,true)
 local sign=p(tour,"CastleTourGuide",s.Position+Vector3.new(-20,3,-5),Vector3.new(12,4,.6),PALETTE.dark,M.Slate,false)
 glyph(sign,"城を探索  •  CASTLE TOUR")
 local prompt=Instance.new("ProximityPrompt")
 prompt.Name="VB002_EnterCastle";prompt.ActionText="城へ移動";prompt.ObjectText="王城探索"
 prompt.RequiresLineOfSight=false;prompt.MaxActivationDistance=16;prompt.HoldDuration=0;prompt.Parent=entry
 prompt.Triggered:Connect(function(plr:Player)
  if plr.Character then plr.Character:PivotTo(CFrame.new(base+Vector3.new(0,4,-33))) end
 end)
 print("[VB002] lobby tour ready",baseTile.Position)
end)