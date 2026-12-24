#!/usr/bin/env python3
"""Generate Module 05: HarshUnlimited Crates Plaza (Sponge Schematic v2)."""
import gzip, struct
from pathlib import Path

W=41; H=18; L=41
PALETTE=[
 "minecraft:air","minecraft:snow_block","minecraft:smooth_quartz",
 "minecraft:quartz_bricks","minecraft:calcite","minecraft:polished_diorite",
 "minecraft:dark_prismarine","minecraft:prismarine_bricks",
 "minecraft:cyan_stained_glass","minecraft:sea_lantern","minecraft:lantern",
 "minecraft:spruce_fence","minecraft:stone_brick_wall","minecraft:amethyst_block",
 "minecraft:gold_block","minecraft:chiseled_quartz_block","minecraft:quartz_pillar"
]
P={b:i for i,b in enumerate(PALETTE)}
data=bytearray(W*H*L)
def put(x,y,z,b):
 if -20<=x<=20 and -20<=z<=20 and 0<=y<H:
  data[(y*L+(z+20))*W+(x+20)]=P[b]
def fill(x1,x2,y,z1,z2,b):
 for z in range(z1,z2+1):
  for x in range(x1,x2+1): put(x,y,z,b)
def pillar(x,z,y1,y2,b):
 for y in range(y1,y2+1): put(x,y,z,b)

# Layered square plaza floor, 41x41
fill(-20,20,0,-20,20,"minecraft:polished_diorite")
fill(-19,19,1,-19,19,"minecraft:smooth_quartz")
fill(-18,18,2,-18,18,"minecraft:snow_block")
for i in range(-20,21):
 for x,z in [(i,-20),(i,20),(-20,i),(20,i)]:
  put(x,2,z,"minecraft:dark_prismarine")
for i in range(-16,17):
 for x,z in [(i,-16),(i,16),(-16,i),(16,i)]:
  put(x,3,z,"minecraft:quartz_bricks")
for i in range(-15,16):
 put(i,3,0,"minecraft:cyan_stained_glass")
 put(0,3,i,"minecraft:cyan_stained_glass")
# Central medallion
for x in range(-4,5):
 for z in range(-4,5):
  put(x,3,z,"minecraft:chiseled_quartz_block")
for x,z in [(0,0),(1,0),(-1,0),(0,1),(0,-1)]:
 put(x,4,z,"minecraft:sea_lantern")
put(0,5,0,"minecraft:amethyst_block")
# Open-sided pavilion: square perimeter roof beams
for i in range(-12,13):
 for x,z in [(i,-12),(i,12),(-12,i),(12,i)]:
  put(x,8,z,"minecraft:quartz_bricks")
  put(x,9,z,"minecraft:cyan_stained_glass")
# Corner columns and caps
for x in (-11,11):
 for z in (-11,11):
  pillar(x,z,3,12,"minecraft:quartz_pillar")
  put(x,13,z,"minecraft:gold_block")
  put(x,14,z,"minecraft:sea_lantern")
# roof cross ribs
for i in range(-10,11):
 put(i,8,0,"minecraft:quartz_pillar")
 put(0,8,i,"minecraft:quartz_pillar")
# roof centre glass lantern feature
for x in range(-3,4):
 for z in range(-3,4):
  if max(abs(x),abs(z))<=3: put(x,10,z,"minecraft:cyan_stained_glass")
for x,z in [(0,0),(2,0),(-2,0),(0,2),(0,-2)]:
 put(x,11,z,"minecraft:sea_lantern")
put(0,12,0,"minecraft:amethyst_block")
# Four crate plinths; clear 3x3 top surfaces for actual crates
for x,z in [(-7,0),(7,0),(0,-7),(0,7)]:
 for dx in range(-2,3):
  for dz in range(-2,3): put(x+dx,3,z+dz,"minecraft:polished_diorite")
 for dx,dz in [(-2,-2),(2,-2),(-2,2),(2,2)]:
  pillar(x+dx,z+dz,4,6,"minecraft:stone_brick_wall")
 put(x,4,z,"minecraft:sea_lantern")
 put(x,5,z,"minecraft:cyan_stained_glass")
 put(x,6,z,"minecraft:gold_block")
# Entrance markers and corner accents
for x,z in [(0,-19),(0,19),(-19,0),(19,0)]:
 pillar(x,z,3,6,"minecraft:quartz_pillar")
 put(x,7,z,"minecraft:sea_lantern")
 put(x,8,z,"minecraft:cyan_stained_glass")
for x,z in [(-17,-17),(17,-17),(-17,17),(17,17)]:
 put(x,3,z,"minecraft:dark_prismarine")
 put(x,4,z,"minecraft:amethyst_block")
 put(x,5,z,"minecraft:sea_lantern")

def n(s): 
 b=s.encode(); return struct.pack(">H",len(b))+b
def tag(t,k,v): return bytes([t])+n(k)+v
def it(k,v): return tag(3,k,struct.pack(">i",v))
def st(k,v): return tag(2,k,struct.pack(">h",v))
def ba(k,v): return tag(7,k,struct.pack(">i",len(v))+v)
pal=b"".join(tag(3,b,struct.pack(">i",i)) for b,i in P.items())+b"\\x00"
root=bytearray()
root+=it("Version",2)+it("DataVersion",4903)
root+=st("Width",W)+st("Height",H)+st("Length",L)
root+=it("PaletteMax",len(PALETTE))+tag(10,"Palette",pal)
root+=ba("BlockData",bytes(data))
root+=tag(11,"Offset",struct.pack(">i",3)+struct.pack(">iii",0,0,0))
root+=b"\\x00"
raw=b"\\x0a"+n("Schematic")+bytes(root)
out=Path("output/HarshUnlimited_05_Crates_Plaza.schem")
out.parent.mkdir(exist_ok=True)
out.write_bytes(gzip.compress(raw,compresslevel=6))
print(f"Created {out}; dimensions {W}x{H}x{L}; non-air blocks {sum(v!=0 for v in data):,}; bytes {out.stat().st_size:,}")
