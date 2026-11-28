from pathlib import Path
import ctypes
src=Path(__file__).with_name('NeutralKnightPresentation.luau').read_text()
lib=ctypes.CDLL('liblua5.4.so.0')
lib.luaL_newstate.restype=ctypes.c_void_p
lib.luaL_openlibs.argtypes=[ctypes.c_void_p]
lib.luaL_loadbufferx.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p,ctypes.c_char_p]; lib.luaL_loadbufferx.restype=ctypes.c_int
lib.lua_pcallk.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_longlong,ctypes.c_void_p];lib.lua_pcallk.restype=ctypes.c_int
lib.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p]; lib.lua_tolstring.restype=ctypes.c_char_p
lib.lua_close.argtypes=[ctypes.c_void_p]
# Mock only the APIs invoked by the local-render module. CFrame mock checks
# translation and object lifecycle; it deliberately does not simulate Roblox rotation/rendering.
mock=r'''
local now=0
os.clock=function() return now end
math.clamp=function(a,b,c) return math.max(b,math.min(c,a)) end
local vmt={}
Vector3={new=function(x,y,z)return setmetatable({X=x or 0,Y=y or 0,Z=z or 0},vmt)end}
vmt.__add=function(a,b)return Vector3.new(a.X+b.X,a.Y+b.Y,a.Z+b.Z)end
vmt.__sub=function(a,b)return Vector3.new(a.X-b.X,a.Y-b.Y,a.Z-b.Z)end
vmt.__mul=function(a,b)return Vector3.new(a.X*b,a.Y*b,a.Z*b)end
vmt.__unm=function(a)return a*(-1)end
vmt.__index=function(a,k)if k=='Magnitude' then return math.sqrt(a.X*a.X+a.Y*a.Y+a.Z*a.Z)end end
local cmt={}
CFrame={new=function(x,y,z)if type(x)=='table' then return setmetatable({Position=x},cmt)end return setmetatable({Position=Vector3.new(x,y,z)},cmt)end}
CFrame.Angles=function()return CFrame.new()end
cmt.__mul=function(a,b)return CFrame.new(a.Position+b.Position)end
cmt.__index=function(a,k)if k=='Rotation' then return CFrame.new() elseif k=='Lerp' then return function(a,b,t)return CFrame.new(a.Position+(b.Position-a.Position)*t)end end end
Color3={fromRGB=function(r,g,b)return r*65536+g*256+b end}
Enum={Material={Metal='Metal',Fabric='Fabric',SmoothPlastic='SmoothPlastic'},PartType={Ball='Ball',Cylinder='Cylinder'},SurfaceType={Smooth='Smooth'},BulkMoveMode={FireCFrameChanged='FireCFrameChanged'}}
local inst={};local mt={}
function inst:IsA(k)return k==self.ClassName or k=='BasePart' and (self.ClassName=='Part' or self.ClassName=='WedgePart') end
function inst:FindFirstChild(name)for _,c in ipairs(self._children)do if c.Name==name then return c end end end
function inst:FindFirstChildOfClass(k)for _,c in ipairs(self._children)do if c.ClassName==k then return c end end end
function inst:GetChildren()local o={} for i,x in ipairs(self._children)do o[i]=x end return o end
function inst:GetDescendants()local a={} for _,c in ipairs(self._children)do a[#a+1]=c;for _,d in ipairs(c:GetDescendants())do a[#a+1]=d end end return a end
function inst:GetAttribute(k)return self._attrs[k]end
function inst:SetAttribute(k,v)self._attrs[k]=v end
function inst:Destroy()for _,c in ipairs(self:GetChildren())do c:Destroy()end self.Parent=nil self.destroyed=true end
mt.__index=function(a,k)if k=='Parent' then return rawget(a,'_parent') elseif k=='Position' then return a.CFrame and a.CFrame.Position else return inst[k] end end
mt.__newindex=function(a,k,v)if k~='Parent' then rawset(a,k,v);return end local old=rawget(a,'_parent');if old then for i,x in ipairs(old._children)do if x==a then table.remove(old._children,i);break end end end;rawset(a,'_parent',v);if v then table.insert(v._children,a) end end
Instance={new=function(k)return setmetatable({ClassName=k,Name=k,_children={},_attrs={},LocalTransparencyModifier=0,Transparency=0},mt)end}
workspace=Instance.new('Folder');workspace.CurrentCamera={CFrame=CFrame.new()}
local calls=0;local maxMoved=0
function workspace:BulkMoveTo(parts,frames,mode)
 assert(#parts==#frames and mode=='FireCFrameChanged')
 maxMoved=math.max(maxMoved,#parts);calls=calls+1
 for i,p in ipairs(parts)do assert(p.Anchored and not p.CanCollide and not p.CanTouch and not p.CanQuery and p.Parent);p.CFrame=frames[i]end
end
local arena=Instance.new('Folder');arena.Parent=workspace
local swarm=Instance.new('Folder');swarm.Name='NeutralHorde';swarm.Parent=arena
local liveField=true
local CastleApproach={currentField=function()if liveField then return arena end end}
local records,hidden,occluded={},{},{}
Players={LocalPlayer=Instance.new('Player')}
local callback=nil
RunService={Heartbeat={Connect=function(_,fn)callback=fn;return {Disconnect=function()callback=nil end}end}}
warn=function(...) error(table.concat({...},' ')) end
local function tick(seconds)now=now+seconds;if callback then callback(seconds)end end
local ids={'ACORN_IMP','BABY_GOLEM','BANNER_KNIGHT','ICE_SLIME','SHY_WRAITH','SPARK_GOBLIN','SPIKE_BOAR','TINY_SHIELD'}
local function spawn(i,position)
 local m=Instance.new('Model');m.Name='HordeSoldier';m:SetAttribute('EGGRUMBLE_Neutral',true);m:SetAttribute('EGGRUMBLE_NeutralSpecies',ids[(i-1)%8+1]);m:SetAttribute('EGGRUMBLE_NeutralInstanceId',tostring(i))
 local root=Instance.new('Part');root.Name='HumanoidRootPart';root.Size=Vector3.new(1.7,2.5,1.5);root.CFrame=CFrame.new(position,2,0);root.Parent=m;m.PrimaryPart=root
 local head=Instance.new('Part');head.Name='Head';head.Parent=m
 local accent=Instance.new('Part');accent.Name='SpeciesAccent';accent.Parent=m
 local h=Instance.new('Humanoid');h.Health=32;h.Parent=m
 m.Parent=swarm;return m
end
'''
test=r'''
local count=0
for key,v in pairs(NeutralKnightPresentation._layouts)do
 count=count+1;assert(#v.near>#v.mid and #v.mid>=20 and #v.near<100)
 local names={};for _,row in ipairs(v.near)do names[row.name]=(names[row.name] or 0)+1;assert(row.size.X>0 and row.size.Y>0 and row.size.Z>0)end
 assert(names.Eye==2 and names.Eyebrow==2 and names.ExpressionMouth==1 and names.SteelBoot==2 and names.RoundedPauldron==2)
 if key=='TINY_SHIELD' then assert(names.RoundShieldSteelRim and names.ShieldRivet==8)end
 if key=='SPARK_GOBLIN' then assert(names.SpearShaft and names.SpearPoint)end
 if key=='BABY_GOLEM' then assert(names.WarHammerHead and names.ArmorSpike==2)end
 print(key,#v.near,#v.mid)
end
assert(count==8)
local models={};for i=1,8 do models[i]=spawn(i,2*i)end
NeutralKnightPresentation.start();tick(.4)
local f=workspace:FindFirstChild('EGGRUMBLE_NeutralKnights_Local');assert(f and #f:GetChildren()==8)
for _,m in ipairs(models)do assert(m.PrimaryPart.LocalTransparencyModifier==1 and m:FindFirstChild('Head').LocalTransparencyModifier==1 and m:FindFirstChildOfClass('Humanoid').Health==32)end
-- Friend seal follows the genuine owner attribute and never changes HP.
models[1]:SetAttribute('EGGRUMBLE_NeutralFriendlyOwnerId','42');tick(.1)
local rig=f:FindFirstChild('Knight_ACORN_IMP');assert(rig:FindFirstChild('ActualCharmSeal').Transparency==0)
models[1]:SetAttribute('EGGRUMBLE_NeutralFriendlyOwnerId',nil);tick(.1);assert(rig:FindFirstChild('ActualCharmSeal').Transparency==1)
-- Actual death and removal; no lingering visual or real-model replacement.
models[2]:FindFirstChildOfClass('Humanoid').Health=0;models[2]:Destroy();tick(.1);assert(not f:FindFirstChild('Knight_BABY_GOLEM'))
-- OFF restores original visibility exactly.
workspace:SetAttribute('P0D_ENABLE_PRIVATE_NEUTRAL_KNIGHT_ART',false);tick(.1)
assert(not workspace:FindFirstChild('EGGRUMBLE_NeutralKnights_Local'));assert(models[1].PrimaryPart.LocalTransparencyModifier==0)
workspace:SetAttribute('P0D_ENABLE_PRIVATE_NEUTRAL_KNIGHT_ART',true)
for i=9,110 do models[i]=spawn(i,10+i*.15)end
for i=1,14 do tick(.4)end
f=workspace:FindFirstChild('EGGRUMBLE_NeutralKnights_Local');assert(f)
local n=0;for _,m in ipairs(f:GetChildren())do n=n+#m:GetChildren() end
assert(n<= (MOBILE and 1100 or 2550));assert(maxMoved<= (MOBILE and 1100 or 2550));assert(calls>0)
print('LOD:',MOBILE and 'touch' or 'PC',#f:GetChildren(),n,'maxMoved',maxMoved)
liveField=false;tick(.4);assert(not workspace:FindFirstChild('EGGRUMBLE_NeutralKnights_Local'))
NeutralKnightPresentation.destroy();assert(callback==nil)
print('PASS: 8 layouts, real-source visibility, charm, death cleanup, OFF, budget, match cleanup, connection cleanup')
'''
for mobile in ('false','true'):
    injected=src.replace(' return M\nend)()', ' M._layouts=layouts\n return M\nend)()')
    code=(f'local MOBILE={mobile}\n'+mock+injected+test).encode()
    L=lib.luaL_newstate();lib.luaL_openlibs(L)
    rc=lib.luaL_loadbufferx(L,code,len(code),b'neutral mock',b't')
    if not rc:rc=lib.lua_pcallk(L,0,0,0,0,None)
    if rc:print(lib.lua_tolstring(L,-1,None));lib.lua_close(L);raise SystemExit(1)
    lib.lua_close(L)
