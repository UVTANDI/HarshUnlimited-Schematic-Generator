#!/usr/bin/env python3
"""Generate Module 07: HarshUnlimited Kits Pavilion (Sponge Schematic v2)."""
import gzip, struct
from pathlib import Path

W,H,L=45,22,41
X0,Z0=-22,-20
PALETTE=[
 "minecraft:air","minecraft:polished_diorite","minecraft:smooth_quartz",
 "minecraft:snow_block","minecraft:quartz_bricks","minecraft:dark_prismarine",
 "minecraft:cyan_stained_glass","minecraft:sea_lantern","minecraft:quartz_pillar",
 "minecraft:lantern","minecraft:spruce_fence","minecraft:amethyst_block",
 "minecraft:gold_block","minecraft:cut_copper","minecraft:oxidized_copper",
 "minecraft:blue_ice","minecraft:packed_ice","minecraft:chiseled_quartz_block",
 "minecraft:glowstone","minecraft:prismarine_bricks","minecraft:stone_brick_wall",
 "minecraft:oak_slab"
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

# 45x41 snow-and-quartz foundation with dark perimeter
fill(-22,22,0,-20,20,"minecraft:polished_diorite")
fill(-21,21,1,-19,19,"minecraft:smooth_quartz")
fill(-20,20,2,-18,18,"minecraft:snow_block")
for i in range(-22,23):
 for x,z in [(i,-20),(i,20),(-22,i),(22,i)]:
  put(x,2,z,"minecraft:dark_prismarine")
for i in range(-18,19):
 put(i,3,-18,"minecraft:quartz_bricks"); put(i,3,18,"minecraft:quartz_bricks")
 put(-20,3,i,"minecraft:quartz_bricks"); put(20,3,i,"minecraft:quartz_bricks")

# Cyan cross-shaped circulation paths and central compass
for z in range(-16,17): put(0,3,z,"minecraft:cyan_stained_glass")
for x in range(-17,18): put(x,3,0,"minecraft:cyan_stained_glass")
for x in range(-3,4):
 for z in range(-3,4): put(x,3,z,"minecraft:chiseled_quartz_block")
for x,z in [(0,0),(1,0),(-1,0),(0,1),(0,-1)]:
 put(x,4,z,"minecraft:sea_lantern")
put(0,5,0,"minecraft:amethyst_block")

# Four open display bays, each with a raised kit pedestal and framed back panel.
# Bays face inward from the four sides; no NPCs or plugin-specific blocks.
bays=[(-12,-9,"north"),(12,-9,"north"),(-12,9,"south"),(12,9,"south")]
for cx,cz,face in bays:
 # 7x7 dark plinth and quartz inset
 for x in range(cx-4,cx+5):
  for z in range(cz-4,cz+5): put(x,3,z,"minecraft:dark_prismarine")
 for x in range(cx-3,cx+4):
  for z in range(cz-3,cz+4): put(x,4,z,"minecraft:smooth_quartz")
 # central pedestal
 for y in range(5,8): put(cx,y,cz,"minecraft:quartz_pillar")
 put(cx,8,cz,"minecraft:sea_lantern")
 put(cx,9,cz,"minecraft:cyan_stained_glass")
 # rear display wall and side uprights
 back_z=cz-4 if face=="north" else cz+4
 for x in range(cx-3,cx+4):
  for y in range(5,12): put(x,y,back_z,"minecraft:dark_prismarine")
 for x in (cx-4,cx+4):
  pillar(x,back_z,4,13,"minecraft:quartz_pillar")
 for x in range(cx-4,cx+5):
  put(x,13,back_z,"minecraft:cyan_stained_glass")
 # roof cap over each bay
 for x in range(cx-4,cx+5):
  for z in range(cz-4,cz+5):
   put(x,14,z,"minecraft:quartz_bricks")
 put(cx,15,cz,"minecraft:amethyst_block")

# Main pavilion frame: tall corner columns, open sides, perimeter roof ring
for x in (-20,20):
 for z in (-18,18):
  pillar(x,z,3,17,"minecraft:quartz_pillar")
  put(x,18,z,"minecraft:sea_lantern")
for x in range(-19,20):
 put(x,17,-18,"minecraft:quartz_bricks")
 put(x,17,18,"minecraft:quartz_bricks")
for z in range(-17,18):
 put(-20,17,z,"minecraft:quartz_bricks")
 put(20,17,z,"minecraft:quartz_bricks")

# Cross-beams and translucent cyan roof skylight, leaving roof mostly open
for x in range(-19,20):
 put(x,17,0,"minecraft:cut_copper")
for z in range(-17,18):
 put(0,17,z,"minecraft:oxidized_copper")
for x in range(-5,6):
 for z in range(-5,6):
  put(x,18,z,"minecraft:cyan_stained_glass")
for x,z in [(-5,-5),(5,-5),(-5,5),(5,5)]:
 pillar(x,z,18,19,"minecraft:amethyst_block")
put(0,19,0,"minecraft:sea_lantern")

# Entrance markers, lanterns, and subtle ice accents
for x,z in [(-20,0),(20,0),(0,-18),(0,18)]:
 put(x,3,z,"minecraft:dark_prismarine")
 put(x,4,z,"minecraft:amethyst_block")
 put(x,5,z,"minecraft:sea_lantern")
for x,z in [(-17,-15),(17,-15),(-17,15),(17,15)]:
 pillar(x,z,3,6,"minecraft:quartz_pillar")
 put(x,7,z,"minecraft:lantern")
 put(x,8,z,"minecraft:cyan_stained_glass")
for x,z in [(-18,-8),(18,-8),(-18,8),(18,8)]:
 put(x,3,z,"minecraft:blue_ice")
 put(x,4,z,"minecraft:packed_ice")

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
out=Path("output/HarshUnlimited_07_Kits_Pavilion.schem")
out.parent.mkdir(parents=True,exist_ok=True)
out.write_bytes(gzip.compress(raw,compresslevel=6))
print(f"Created {out}; dimensions {W}x{H}x{L}; non-air blocks {sum(v!=0 for v in data):,}; bytes {out.stat().st_size:,}")
