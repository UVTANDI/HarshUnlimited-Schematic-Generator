#!/usr/bin/env python3
"""Generate Module 06: HarshUnlimited Info & Leaderboards Plaza (Sponge Schematic v2)."""
import gzip, struct
from pathlib import Path

W,H,L=45,19,41
X0,Z0=-22,-20
PALETTE=[
 "minecraft:air","minecraft:snow_block","minecraft:smooth_quartz",
 "minecraft:quartz_bricks","minecraft:calcite","minecraft:polished_diorite",
 "minecraft:dark_prismarine","minecraft:prismarine_bricks",
 "minecraft:cyan_stained_glass","minecraft:sea_lantern","minecraft:lantern",
 "minecraft:spruce_fence","minecraft:stone_brick_wall","minecraft:amethyst_block",
 "minecraft:gold_block","minecraft:chiseled_quartz_block","minecraft:quartz_pillar",
 "minecraft:oak_sign","minecraft:dark_oak_planks","minecraft:blue_ice",
 "minecraft:oxidized_copper","minecraft:cut_copper","minecraft:glowstone"
]
P={b:i for i,b in enumerate(PALETTE)}
data=bytearray(W*H*L)
def put(x,y,z,b):
 if X0<=x<X0+W and Z0<=z<Z0+L and 0<=y<H:
  data[(y*L+(z-Z0))*W+(x-X0)]=P[b]
def fill(x1,x2,y,z1,z2,b):
 for z in range(z1,z2+1):
  for x in range(x1,x2+1): put(x,y,z,b)
def pillar(x,z,y1,y2,b):
 for y in range(y1,y2+1): put(x,y,z,b)

# 45x41 layered snow-and-quartz plaza
fill(-22,22,0,-20,20,"minecraft:polished_diorite")
fill(-21,21,1,-19,19,"minecraft:smooth_quartz")
fill(-20,20,2,-18,18,"minecraft:snow_block")
for i in range(-22,23):
 for x,z in [(i,-20),(i,20),(-22,i),(22,i)]:
  put(x,2,z,"minecraft:dark_prismarine")
for i in range(-18,19):
 for x,z in [(x if False else i,-18),(i,18),(-20,i),(20,i)]:
  put(x,3,z,"minecraft:quartz_bricks")
# Cyan floor guides converge on the information counter
for z in range(-16,17): put(0,3,z,"minecraft:cyan_stained_glass")
for x in range(-17,18): put(x,3,0,"minecraft:cyan_stained_glass")
# Central compass medallion
for x in range(-4,5):
 for z in range(-4,5): put(x,3,z,"minecraft:chiseled_quartz_block")
for x,z in [(0,0),(1,0),(-1,0),(0,1),(0,-1)]: put(x,4,z,"minecraft:sea_lantern")
put(0,5,0,"minecraft:amethyst_block")

# Rear information pavilion: open front, roof frame and four columns
for x in range(-15,16):
 put(x,10,-13,"minecraft:quartz_bricks")
 put(x,11,-13,"minecraft:cyan_stained_glass")
for z in range(-13,4):
 put(-15,10,z,"minecraft:quartz_bricks")
 put(15,10,z,"minecraft:quartz_bricks")
for x in (-14,14):
 for z in (-12,3):
  pillar(x,z,3,12,"minecraft:quartz_pillar")
  put(x,13,z,"minecraft:sea_lantern")
# roof beams
for x in range(-14,15):
 put(x,10,3,"minecraft:quartz_bricks")
for z in range(-12,4):
 put(-14,10,z,"minecraft:quartz_pillar")
 put(14,10,z,"minecraft:quartz_pillar")
for x in range(-13,14):
 put(x,10,-5,"minecraft:cut_copper")
 put(x,10,-4,"minecraft:oxidized_copper")
# Information counter at back
for x in range(-8,9):
 for z in (-10,-9): put(x,4,z,"minecraft:dark_prismarine")
for x in (-8,8):
 pillar(x,-10,4,7,"minecraft:quartz_pillar")
 put(x,8,-10,"minecraft:sea_lantern")
for x in (-5,0,5):
 put(x,5,-9,"minecraft:glowstone")
 put(x,6,-9,"minecraft:cyan_stained_glass")

# Two leaderboard monument frames, left and right wings
for cx in (-9,9):
 # raised plinth
 for x in range(cx-5,cx+6):
  for z in range(5,9): put(x,3,z,"minecraft:dark_prismarine")
  put(x,4,5,"minecraft:quartz_bricks")
 # board back panel and bright frame
 for x in range(cx-5,cx+6):
  for y in range(5,13):
   put(x,y,9,"minecraft:dark_oak_planks")
 for y in range(5,14):
  put(cx-6,y,9,"minecraft:quartz_pillar")
  put(cx+6,y,9,"minecraft:quartz_pillar")
 for x in range(cx-6,cx+7):
  put(x,5,9,"minecraft:quartz_bricks")
  put(x,13,9,"minecraft:quartz_bricks")
  put(x,14,9,"minecraft:cyan_stained_glass")
 # luminous header and decorative rank bars (blank, ready for holograms)
 put(cx,12,8,"minecraft:sea_lantern")
 for rank in range(3):
  yy=7+rank*2
  put(cx-3,yy,8,"minecraft:gold_block" if rank==0 else "minecraft:cut_copper")
  put(cx,yy,8,"minecraft:cyan_stained_glass")
  put(cx+3,yy,8,"minecraft:sea_lantern")
# side lanterns and approach markers
for x,z in [(-20,-14),(20,-14),(-20,14),(20,14)]:
 pillar(x,z,3,6,"minecraft:quartz_pillar")
 put(x,7,z,"minecraft:sea_lantern")
 put(x,8,z,"minecraft:cyan_stained_glass")
# snow garden accents at front corners
for x,z in [(-18,16),(18,16),(-18,-16),(18,-16)]:
 put(x,3,z,"minecraft:dark_prismarine")
 put(x,4,z,"minecraft:amethyst_block")
 put(x,5,z,"minecraft:sea_lantern")

def n(s):
 b=s.encode(); return struct.pack(">H",len(b))+b
def tag(t,k,v): return bytes([t])+n(k)+v
def it(k,v): return tag(3,k,struct.pack(">i",v))
def st(k,v): return tag(2,k,struct.pack(">h",v))
def ba(k,v): return tag(7,k,struct.pack(">i",len(v))+v)
pal=b"".join(tag(3,b,struct.pack(">i",i)) for b,i in P.items())+b"\x00"
root=bytearray()
root+=it("Version",2)+it("DataVersion",4903)
root+=st("Width",W)+st("Height",H)+st("Length",L)
root+=it("PaletteMax",len(PALETTE))+tag(10,"Palette",pal)
root+=ba("BlockData",bytes(data))
root+=tag(11,"Offset",struct.pack(">i",3)+struct.pack(">iii",0,0,0))
root+=b"\x00"
raw=b"\x0a"+n("Schematic")+bytes(root)
out=Path("output/HarshUnlimited_06_Info_Leaderboards_Plaza.schem")
out.parent.mkdir(exist_ok=True)
out.write_bytes(gzip.compress(raw,compresslevel=6))
print(f"Created {out}; dimensions {W}x{H}x{L}; non-air blocks {sum(v!=0 for v in data):,}; bytes {out.stat().st_size:,}")
