#!/usr/bin/env python3
"""Static, archive-exact regression guard; not a Lua compiler or Studio validation."""
import unittest, zipfile,hashlib,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent
SRC=ROOT/'sources'/'ServerScriptService'
ARTIFACT=ROOT.parent/'EGGRUMBLE_REAL69_RC_20261128.zip'
OUT=ROOT.parent/'EGGRUMBLE_GQ1067_VISUAL_RC69_CANDIDATE.rbxlx'
class TestGQ1067(unittest.TestCase):
 def test_only_three_source_files_modified(self):
  with zipfile.ZipFile(ARTIFACT) as z:
   changed=[]
   for n in z.namelist():
    if n.startswith('sources/') and n.endswith('.luau'):
     f=ROOT/n
     self.assertTrue(f.exists(),n)
     if z.read(n)!=f.read_bytes():changed.append(n)
   self.assertEqual(sorted(changed), sorted([
      'sources/ServerScriptService/EGGRUMBLE_SwarmCombat.luau',
      'sources/ServerScriptService/EGGRUMBLE_LobbyCastleModesPreview.server.luau',
      'sources/ServerScriptService/GQ805_LobbyGuildShop.server.luau']))
 def test_neutral_contract(self):
  s=(SRC/'EGGRUMBLE_SwarmCombat.luau').read_text(encoding='utf-8')
  for marker in ['NEUTRAL_SPACING=2.85','neutralSpacingClear(nil,point,NEUTRAL_SPACING+0.6)',
    'neutralSpacingClear(m,at+step,NEUTRAL_SPACING)',
    'GQ1067_Expression','SPECIES_IDS=NeutralFinisherPolicy.listSpecies()',
    'local LIMIT=110','local NEUTRAL_HEALTH=32','local SPAWN_TICK=.18']:
   self.assertIn(marker,s)
  self.assertEqual(s.count('local function soldier('),1)
  self.assertEqual(s.count('local function addEnemy('),1)
  self.assertNotIn('Enum.HumanoidHealthDisplayType.AlwaysOn',s)
 def test_shop_lifecycle_and_variety(self):
  s=(SRC/'GQ805_LobbyGuildShop.server.luau').read_text('utf8')
  for marker in ['GUARDIAN SHOP','ShopPreview_', 'GQ805_ShopReadOnlyPrompt',
   'EGGRUMBLE_ShopPreviewOnly', 'EGGRUMBLE_NoPurchaseAuthority',
   'WARRIOR','MAGE','NINJA','TRAPPER','BUILDER','BEAST','ZOMBIE',
   'SignatureBlade','ManaCrystal','PsychicSphere','HammerHead','Spellbook',
   'SurfaceGui','GuildRoofWest','GuildRoofEast','EliteGuildPlume','EliteArmBand','罠師','建築士','ゾンビ']:
   self.assertIn(marker,s)
  for s_bad in ['Enum.Material.Leather','Enum.Material.Bone','MarketplaceService','PromptProductPurchase','ProcessReceipt']:
   self.assertNotIn(s_bad,s)
  self.assertEqual(s.count('GQ805_ShopReadOnlyPrompt'),1)
 def test_castle_function_preservation(self):
  s=(SRC/'EGGRUMBLE_LobbyCastleModesPreview.server.luau').read_text('utf8')
  for marker in ['TEAM_PORTAL','BATTLE_ROYALE_PORTAL','CastleSideLeft','CastleSideRight',
   'CastleBackWall','SiegeGate','GQ1067_TEAM_FortressEntry','GateHeraldry',
   'TowerGabledRoof','CastleBattleParapet',
   'prompt(gateTeam,"参加する"','prompt(gateBR,"参加する"']:
   if marker=='GQ1067_TEAM_FortressEntry':
    self.assertIn('"GQ1067_"..theme.."_FortressEntry"',s)
   else:self.assertIn(marker,s)
  self.assertEqual(s.count('local function createWorldCastle('),1)
  self.assertIn('anchor.Transparency=1;anchor.CanCollide=false',s)
 def test_xml_archive_parse(self):
  from xml.etree import ElementTree as ET
  with zipfile.ZipFile(ARTIFACT) as z:
   base=z.read('EGGRUMBLE_REAL69_PRIVATE.rbxlx')
  candidate=OUT.read_bytes()
  self.assertEqual(len(re.findall(b'<Item class="(?:Script|ModuleScript|LocalScript)"',base)),69)
  self.assertEqual(len(re.findall(b'<Item class="(?:Script|ModuleScript|LocalScript)"',candidate)),69)
  ET.fromstring(candidate)
  for marker in [b'GQ1067_Expression',b'GUARDIAN SHOP',b'GQ1067_']:
   self.assertIn(marker,candidate)
if __name__=='__main__':unittest.main(verbosity=2)