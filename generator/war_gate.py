#!/usr/bin/env python3
"""Generate Module 08: HarshUnlimited War Gate (Sponge Schematic v2)."""
import gzip, struct
from pathlib import Path

W,H,L=45,30,41
X0,Z0=-22,-20
PALETTE=[
 "minecraft:air","minecraft:polished_diorite","minecraft:smooth_quartz",
 "minecraft:snow_block","minecraft:dark_prismarine","minecraft:prismarine_bricks",
 "minecraft:quartz_bricks","minecraft:quartz_pillar","minecraft:cyan_stained_glass",
 "minecraft:sea_lantern","minecraft:amethyst_block","minecraft:cut_copper",
 "minecraft:oxidized_copper","minecraft:lantern","minecraft:stone_brick_wall",
 "minecraft:chiseled_quartz_block","minecraft:blue_ice","minecraft:packed_ice",
 "minecraft:gold_block","minecraft:glowstone","minecraft:iron_bars",
 "minecraft:polished_blackstone_bricks"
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

# Broad 45x41 snowy approach platform with a dark perimeter.
fill(-22,22,0,-20,20,"minecraft:polished_diorite")
fill(-21,21,1,-19,19,"minecraft:smooth_quartz")
fill(-20,20,2,-18,18,"minecraft:snow_block")
for i in range(-22,23):
 for x,z in [(i,-20),(i,20),(-22,i),(22,i)]:
  put(x,2,z,"minecraft:dark_prismarine")
for i in range(-18,19):
 put(i,3,0,"minecraft:cyan_stained_glass")
for x in range(-17,18):
 put(x,3,0,"minecraft:cyan_stained_glass")
# Gate threshold and central floor emblem.
fill(-8,8,3,-3,3,"minecraft:dark_prismarine")
fill(-7,7,4,-2,2,"minecraft:quartz_bricks")
for x in range(-5,6):
 put(x,5,0,"minecraft:cyan_stained_glass")
for x,z in [(-3,-2),(3,-2),(-3,2),(3,2)]:
 put(x,5,z,"minecraft:sea_lantern")
put(0,5,0,"minecraft:amethyst_block")

# Monumental twin gate towers flanking a clear 13-block-wide passage.
for cx in (-13,13):
 for dx in range(-4,5):
  for z in range(-5,6):
   put(cx+dx,3,z,"minecraft:dark_prismarine")
   put(cx+dx,4,z,"minecraft:quartz_bricks")
 for y in range(5,24):
  for dx in (-4,-3,3,4):
   put(cx+dx,y,-5,"minecraft:quartz_pillar")
   put(cx+dx,y,5,"minecraft:quartz_pillar")
  for z in range(-4,5):
   put(cx-4,y,z,"minecraft:prismarine_bricks")
   put(cx+4,y,z,"minecraft:prismarine_bricks")
 # Tower corner ribs and luminous vertical accents.
 for dx in (-4,4):
  for z in (-5,5):
   pillar(cx+dx,z,5,25,"minecraft:quartz_pillar")
   put(cx+dx,26,z,"minecraft:sea_lantern")
 for y in range(8,23,4):
  put(cx-4,y,0,"minecraft:cyan_stained_glass")
  put(cx+4,y,0,"minecraft:cyan_stained_glass")
 # Crown battlements.
 for dx in range(-4,5,2):
  for z in (-5,5):
   put(cx+dx,25,z,"minecraft:stone_brick_wall")
 for z in range(-4,5,2):
  for x in (cx-4,cx+4):
   put(x,25,z,"minecraft:stone_brick_wall")
 # Tower crown caps.
 for dx in range(-3,4):
  for z in range(-4,5):
   put(cx+dx,24,z,"minecraft:quartz_bricks")
 put(cx,27,0,"minecraft:amethyst_block")
 put(cx,28,0,"minecraft:sea_lantern")

# Heavy overhead arch, with a clear 13-wide by 19-high opening.
for x in range(-17,18):
 for z in (-5,-4,4,5):
  put(x,23,z,"minecraft:dark_prismarine")
  put(x,24,z,"minecraft:quartz_bricks")
for x in range(-16,17):
 put(x,24,-5,"minecraft:quartz_pillar")
 put(x,24,5,"minecraft:quartz_pillar")
for x in range(-15,16):
 put(x,25,-5,"minecraft:cut_copper")
 put(x,25,5,"minecraft:oxidized_copper")
for x in range(-12,13):
 put(x,25,0,"minecraft:cyan_stained_glass")
for x in range(-10,11):
 put(x,26,0,"minecraft:amethyst_block")
put(0,27,0,"minecraft:sea_lantern")

# Side approach pylons, ice inlays, and lanterns; passage remains unobstructed.
for x in (-20,20):
 for z in (-12,-6,6,12):
  pillar(x,z,3,8,"minecraft:quartz_pillar")
  put(x,9,z,"minecraft:sea_lantern")
  put(x,10,z,"minecraft:cyan_stained_glass")
for z in range(-16,17):
 put(-19,3,z,"minecraft:blue_ice")
 put(19,3,z,"minecraft:blue_ice")
for x,z in [(-18,-17),(18,-17),(-18,17),(18,17)]:
 put(x,3,z,"minecraft:dark_prismarine")
 put(x,4,z,"minecraft:amethyst_block")
 put(x,5,z,"minecraft:lantern")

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
out=Path("output/HarshUnlimited_08_War_Gate.schem")
out.parent.mkdir(parents=True,exist_ok=True)
out.write_bytes(gzip.compress(raw,compresslevel=6))
print(f"Created {out}; dimensions {W}x{H}x{L}; non-air blocks {sum(v!=0 for v in data):,}; bytes {out.stat().st_size:,}")
