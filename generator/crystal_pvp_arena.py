#!/usr/bin/env python3
"""Generate Module 09: HarshUnlimited Crystal PvP Arena (Sponge Schematic v2)."""
import gzip, struct
from pathlib import Path

W,H,L=61,18,61
X0,Z0=-30,-30
PALETTE=[
 "minecraft:air","minecraft:polished_blackstone_bricks","minecraft:obsidian",
 "minecraft:crying_obsidian","minecraft:bedrock","minecraft:polished_deepslate",
 "minecraft:deepslate_tiles","minecraft:cyan_stained_glass","minecraft:sea_lantern",
 "minecraft:amethyst_block","minecraft:iron_bars","minecraft:dark_prismarine",
 "minecraft:prismarine_bricks","minecraft:smooth_quartz","minecraft:snow_block",
 "minecraft:blue_ice","minecraft:packed_ice","minecraft:glowstone",
 "minecraft:quartz_pillar","minecraft:lantern","minecraft:netherite_block",
 "minecraft:chiseled_polished_blackstone"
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

# 61x61 snow-trimmed arena apron.
fill(-30,30,0,-30,30,"minecraft:polished_deepslate")
fill(-29,29,1,-29,29,"minecraft:dark_prismarine")
fill(-27,27,2,-27,27,"minecraft:snow_block")
for i in range(-30,31):
    for x,z in [(i,-30),(i,30),(-30,i),(30,i)]:
        put(x,2,z,"minecraft:polished_blackstone_bricks")
# Main 41x41 combat floor: dark, uncluttered and level.
fill(-21,21,3,-21,21,"minecraft:obsidian")
fill(-20,20,4,-20,20,"minecraft:polished_blackstone_bricks")
# Fine grid and cardinal cyan direction markers.
for i in range(-20,21,5):
    for j in range(-20,21):
        put(i,5,j,"minecraft:crying_obsidian")
        put(j,5,i,"minecraft:crying_obsidian")
for x,z in [(0,-19),(19,0),(0,19),(-19,0)]:
    for d in range(-2,3):
        put(x+d,5,z,"minecraft:cyan_stained_glass")
    put(x,5,z,"minecraft:sea_lantern")
# Central 9x9 crystal staging pad; obsidian is a valid crystal support block.
fill(-4,4,5,-4,4,"minecraft:obsidian")
fill(-3,3,6,-3,3,"minecraft:polished_blackstone_bricks")
for x,z in [(-3,-3),(3,-3),(-3,3),(3,3)]:
    put(x,6,z,"minecraft:crying_obsidian")
    put(x,7,z,"minecraft:sea_lantern")
put(0,6,0,"minecraft:chiseled_polished_blackstone")
# Four low cover anchors around the outer combat lanes, leaving center open.
for cx,cz in [(-15,-15),(15,-15),(-15,15),(15,15)]:
    fill(cx-2,cx+2,5,cz-2,cz+2,"minecraft:obsidian")
    for dx,dz in [(-2,-2),(2,-2),(-2,2),(2,2)]:
        pillar(cx+dx,cz+dz,6,8,"minecraft:crying_obsidian")
    put(cx,6,cz,"minecraft:netherite_block")
# Four entry gates and low perimeter wall; open sightlines for combat.
for i in range(-21,22):
    for x,z in [(i,-22),(i,22),(-22,i),(22,i)]:
        put(x,5,z,"minecraft:polished_blackstone_bricks")
        put(x,6,z,"minecraft:iron_bars")
# Leave 7-wide openings at each cardinal midpoint.
for d in range(-3,4):
    for x,z in [(d,-22),(d,22),(-22,d),(22,d)]:
        put(x,5,z,"minecraft:dark_prismarine")
        put(x,6,z,"minecraft:air")
# Raised spectator decks at four corners, outside the fighting floor.
for cx,cz in [(-25,-25),(25,-25),(-25,25),(25,25)]:
    fill(cx-4,cx+4,5,cz-4,cz+4,"minecraft:polished_deepslate")
    fill(cx-3,cx+3,6,cz-3,cz+3,"minecraft:smooth_quartz")
    for dx,dz in [(-4,-4),(4,-4),(-4,4),(4,4)]:
        pillar(cx+dx,cz+dz,6,10,"minecraft:quartz_pillar")
        put(cx+dx,11,cz+dz,"minecraft:sea_lantern")
    for dx in range(-3,4):
        put(cx+dx,7,cz-4,"minecraft:iron_bars")
        put(cx+dx,7,cz+4,"minecraft:iron_bars")
    for dz in range(-3,4):
        put(cx-4,7,cz+dz,"minecraft:iron_bars")
        put(cx+4,7,cz+dz,"minecraft:iron_bars")
# Corner beacons and restrained cyan lighting.
for x,z in [(-28,-28),(28,-28),(-28,28),(28,28)]:
    pillar(x,z,3,7,"minecraft:polished_blackstone_bricks")
    put(x,8,z,"minecraft:sea_lantern")
    put(x,9,z,"minecraft:cyan_stained_glass")
# Decorative ice bands on the outer apron.
for i in range(-18,19):
    put(i,3,-28,"minecraft:blue_ice")
    put(i,3,28,"minecraft:blue_ice")
    put(-28,3,i,"minecraft:packed_ice")
    put(28,3,i,"minecraft:packed_ice")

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
out=Path("output/HarshUnlimited_09_Crystal_PvP_Arena.schem")
out.parent.mkdir(parents=True,exist_ok=True)
out.write_bytes(gzip.compress(raw,compresslevel=6))
print(f"Created {out}; dimensions {W}x{H}x{L}; non-air blocks {sum(v!=0 for v in data):,}; bytes {out.stat().st_size:,}")
