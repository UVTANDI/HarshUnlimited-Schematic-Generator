#!/usr/bin/env python3
"""HarshUnlimited single-piece Christmas / Green Revolution / Cyan lobby.
Sponge Schematic v2, 273 x 132 x 275. Coordinates are local 0..272, 0..131, 0..274.
"""
from pathlib import Path
import gzip, struct, math
import numpy as np

W,H,L = 273,132,275
OUT = Path("output/HarshUnlimited_Christmas_Green_Revolution_Lobby.schem")
NAMES = [
 "minecraft:air","minecraft:stone","minecraft:dirt","minecraft:grass_block",
 "minecraft:snow_block","minecraft:snow","minecraft:smooth_quartz","minecraft:quartz_bricks",
 "minecraft:polished_diorite","minecraft:white_concrete","minecraft:calcite","minecraft:green_concrete","minecraft:lime_concrete",
 "minecraft:emerald_block","minecraft:moss_block","minecraft:mossy_stone_bricks",
 "minecraft:spruce_log","minecraft:spruce_leaves","minecraft:dark_oak_leaves",
 "minecraft:dark_prismarine","minecraft:prismarine","minecraft:cyan_concrete",
 "minecraft:cyan_stained_glass","minecraft:light_blue_stained_glass","minecraft:sea_lantern",
 "minecraft:lantern","minecraft:chain","minecraft:red_concrete","minecraft:red_wool",
 "minecraft:gold_block","minecraft:amethyst_block","minecraft:blue_ice","minecraft:packed_ice",
 "minecraft:water","minecraft:stone_bricks","minecraft:quartz_pillar","minecraft:iron_bars",
 "minecraft:glowstone","minecraft:oxidized_copper","minecraft:oak_leaves","minecraft:barrel",
 "minecraft:bookshelf","minecraft:polished_andesite","minecraft:deepslate_tiles"
]
P={n:i for i,n in enumerate(NAMES)}
A=np.zeros((H,L,W),dtype=np.uint8)
def b(name): return P["minecraft:"+name]
def put(x,y,z,name):
    if 0<=x<W and 0<=y<H and 0<=z<L: A[y,z,x]=b(name)
def cub(x1,x2,y1,y2,z1,z2,name):
    x1=max(0,x1);x2=min(W-1,x2);y1=max(0,y1);y2=min(H-1,y2);z1=max(0,z1);z2=min(L-1,z2)
    if x1<=x2 and y1<=y2 and z1<=z2: A[y1:y2+1,z1:z2+1,x1:x2+1]=b(name)
def ring(cx,cz,r,y,name,inner=0):
    zz,xx=np.ogrid[:L,:W]; d=(xx-cx)**2+(zz-cz)**2
    A[y,(d<=r*r)&(d>=inner*inner)]=b(name)
def line(x1,z1,x2,z2,y,name,width=1):
    n=max(abs(x2-x1),abs(z2-z1),1)
    for i in range(n+1):
        x=round(x1+(x2-x1)*i/n);z=round(z1+(z2-z1)*i/n)
        cub(x-width//2,x+(width-1)//2,y,y,z-width//2,z+(width-1)//2,name)
def box_shell(cx,cz,rx,rz,base,ht,wall="lime_concrete",roof="dark_prismarine",front="south"):
    x1,x2=cx-rx,cx+rx;z1,z2=cz-rz,cz+rz;top=base+ht
    cub(x1-2,x2+2,base-2,base-1,z1-2,z2+2,"polished_andesite")
    cub(x1,x2,base,base,z1,z2,"smooth_quartz")
    # wall bands with deliberate broad windows
    for y in range(base+1,top):
        for x in range(x1,x2+1):
            if y in (base+1,base+2,top-1) or x in (x1,x2) or (x-x1)%12<2:
                put(x,y,z1,wall); put(x,y,z2,wall)
        for z in range(z1,z2+1):
            if y in (base+1,base+2,top-1) or z in (z1,z2) or (z-z1)%12<2:
                put(x1,y,z,wall);put(x2,y,z,wall)
    # glass bays
    for x in range(x1+3,x2-2,12):
        cub(x,x+5,base+4,top-3,z1,z1,"light_blue_stained_glass")
        cub(x,x+5,base+4,top-3,z2,z2,"cyan_stained_glass")
    for z in range(z1+3,z2-2,12):
        cub(x1,x1,base+4,top-3,z,z+5,"cyan_stained_glass")
        cub(x2,x2,base+4,top-3,z,z+5,"light_blue_stained_glass")
    # four structural piers and roof layers
    for x in (x1,x2):
        for z in (z1,z2):
            cub(x-1,x+1,base,top+5,z-1,z+1,"quartz_pillar")
            put(x,top+6,z,"sea_lantern")
    cub(x1-3,x2+3,top,top+2,z1-3,z2+3,roof)
    cub(x1-2,x2+2,top+3,top+3,z1-2,z2+2,wall)
    cub(cx-5,cx+5,top+3,top+3,cz-5,cz+5,"light_blue_stained_glass")
    # entrance opening and portico on south face
    cub(cx-5,cx+5,base+1,base+11,z2,z2,"air")
    for x in (cx-7,cx+7): cub(x,x,base,base+13,z2-2,z2,"quartz_pillar")
    cub(cx-9,cx+9,base+13,base+14,z2-3,z2+1,"sea_lantern")
    # patterned interior floor
    for z in range(cz-rz+4,cz+rz-3,8):
        line(cx-rx+4,z,cx+rx-4,z,base,"green_concrete",2)
    for dx in (-rx//2,0,rx//2):
        for dz in (-rz//2,rz//2):
            cub(cx+dx,cx+dx,top-5,top-3,cz+dz,cz+dz,"chain")
            put(cx+dx,top-6,cz+dz,"lantern")
def spruce(cx,cz,base=5,height=24,radius=9):
    cub(cx-1,cx+1,base,base+height,cz-1,cz+1,"spruce_log")
    for t in range(6):
        y=base+3+t*3; r=max(2,radius-t)
        for dy in range(3):
            rr=max(1,r-dy)
            ring(cx,cz,rr,y+dy,"spruce_leaves")
        for ang in range(0,360,45):
            x=round(cx+math.cos(math.radians(ang))*r)
            z=round(cz+math.sin(math.radians(ang))*r)
            put(x,y+1,z,"snow")
            if t%2==0: put(round(cx+math.cos(math.radians(ang))*(r-2)),y+1,round(cz+math.sin(math.radians(ang))*(r-2)),"sea_lantern")
    put(cx,base+height+1,cz,"gold_block")
    for ang in range(0,360,90):
        put(cx+2*round(math.cos(math.radians(ang))),base+height+1,cz+2*round(math.sin(math.radians(ang))),"glowstone")
# Raised landscaped landmass with deep foundation, grass top and snowy perimeter.
cub(0,W-1,0,1,0,L-1,"deepslate_tiles")
cub(0,W-1,2,3,0,L-1,"dirt")
cub(0,W-1,4,4,0,L-1,"grass_block")
for z in range(L):
    for x in range(W):
        edge=min(x,W-1-x,z,L-1-z)
        if edge<5: put(x,5,z,"snow_block")
        elif edge<9 and (x*3+z*7)%4==0: put(x,5,z,"moss_block")
# Central monumental arrival plaza and radial design.
cx,cz=136,137
ring(cx,cz,53,5,"polished_andesite")
ring(cx,cz,50,6,"smooth_quartz")
ring(cx,cz,46,6,"white_concrete")
ring(cx,cz,42,6,"green_concrete",39)
ring(cx,cz,37,6,"cyan_concrete",35)
ring(cx,cz,33,6,"smooth_quartz")
ring(cx,cz,28,6,"dark_prismarine",26)
ring(cx,cz,23,6,"white_concrete")
ring(cx,cz,18,7,"emerald_block")
ring(cx,cz,14,8,"snow_block")
for ang in range(0,360,30):
    q=math.radians(ang)
    line(round(cx+20*math.cos(q)),round(cz+20*math.sin(q)),round(cx+49*math.cos(q)),round(cz+49*math.sin(q)),7,"sea_lantern",2)
# central Christmas tree and stepped plinth
for r,y,mat in [(12,7,"dark_prismarine"),(9,8,"emerald_block"),(6,9,"snow_block")]: ring(cx,cz,r,y,mat)
spruce(cx,cz,10,36,13)
# Four connected game-mode halls, cardinal support buildings and district pavilions.
box_shell(67,67,24,21,5,21,"lime_concrete","dark_prismarine")
box_shell(205,67,24,21,5,21,"green_concrete","oxidized_copper")
box_shell(67,207,24,21,5,21,"green_concrete","dark_prismarine")
box_shell(205,207,24,21,5,21,"lime_concrete","oxidized_copper")
# Interior gateway frames (visual placeholders only; actual NPCs/plugin portals configured later)
for hx,hz in [(67,67),(205,67),(67,207),(205,207)]:
    for dx in (-12,0,12):
        x=hx+dx;z=hz+19
        cub(x-3,x+3,7,19,z,z,"cyan_concrete")
        cub(x-2,x+2,8,18,z,z,"light_blue_stained_glass")
        put(x,19,z,"sea_lantern")
# Northern events pavilion; southern information / leaderboard pavilion.
box_shell(136,42,30,18,5,25,"emerald_block","oxidized_copper")
box_shell(136,232,30,18,5,23,"lime_concrete","dark_prismarine")
# East crates pavilion; west kits pavilion.
box_shell(237,137,18,28,5,18,"green_concrete","prismarine")
box_shell(35,137,18,28,5,18,"lime_concrete","dark_prismarine")
# Four main avenues, broad paving, cyan edge lines, and green median strips.
for z in range(0,L):
    cub(130,142,5,5,z,z,"polished_andesite")
    cub(127,129,5,5,z,z,"cyan_concrete")
    cub(143,145,5,5,z,z,"cyan_concrete")
for x in range(W):
    cub(x,x,5,5,131,143,"polished_andesite")
    cub(x,x,5,5,128,130,"cyan_concrete")
    cub(x,x,5,5,144,146,"cyan_concrete")
# Secondary connectors from plaza to district buildings.
for hx,hz in [(67,67),(205,67),(67,207),(205,207),(136,42),(136,232),(237,137),(35,137)]:
    line(cx,cz,hx,hz,5,"smooth_quartz",9)
    line(cx,cz,hx,hz,6,"green_concrete",2)
# Courtyard gardens and fountains, ornamental geometry.
for gx,gz in [(34,34),(238,34),(34,240),(238,240)]:
    ring(gx,gz,17,5,"moss_block")
    ring(gx,gz,12,6,"polished_diorite")
    ring(gx,gz,8,7,"dark_prismarine")
    cub(gx-3,gx+3,8,8,gz-3,gz+3,"water")
    cub(gx-1,gx+1,9,11,gz-1,gz+1,"sea_lantern")
    for ang in range(0,360,90):
        tx=gx+round(21*math.cos(math.radians(ang)));tz=gz+round(21*math.sin(math.radians(ang)))
        spruce(tx,tz,5,13,5)
# Tree-lined promenade and planted strips.
for z in range(20,260,24):
    for x in (18,48,94,178,224,254):
        if (abs(x-cx)<48 and abs(z-cz)<58): continue
        ring(x,z,5,5,"moss_block",3)
        spruce(x,z,5,15,5)
# Tall corner and cardinal towers with green/cyan crowns.
for tx,tz in [(18,18),(254,18),(18,256),(254,256),(136,16),(136,258),(16,137),(256,137)]:
    cub(tx-6,tx+6,5,8,tz-6,tz+6,"stone_bricks")
    for x,z in [(tx-4,tz-4),(tx+4,tz-4),(tx-4,tz+4),(tx+4,tz+4)]:
        cub(x-1,x+1,9,42,z-1,z+1,"quartz_pillar")
    cub(tx-7,tx+7,43,46,tz-7,tz+7,"dark_prismarine")
    cub(tx-5,tx+5,47,50,tz-5,tz+5,"green_concrete")
    cub(tx-2,tx+2,51,53,tz-2,tz+2,"sea_lantern")
    cub(tx,tx,54,63,tz,tz,"iron_bars")
    put(tx,64,tz,"amethyst_block")
# Monumental southern entrance gate.
for gx in (108,164):
    cub(gx-3,gx+3,5,39,259,263,"quartz_pillar")
    cub(gx-5,gx+5,40,44,258,264,"emerald_block")
    for y in range(12,38,5): put(gx,y,261,"sea_lantern")
cub(108,164,39,44,258,264,"dark_prismarine")
cub(119,153,40,42,258,264,"cyan_concrete")
for dx in range(-15,16):
    put(136+dx,45-abs(dx)//4,261,"snow_block")
# Roof snow caps, planters, and vertical festive spires.
for bx,bz,rx,rz,top in [(67,67,24,21,28),(205,67,24,21,28),(67,207,24,21,28),(205,207,24,21,28),(136,42,30,18,33),(136,232,30,18,31),(237,137,18,28,26),(35,137,18,28,26)]:
    for dx in range(-rx+4,rx-2,8):
        for dz in (-rz+3,rz-3):
            cub(bx+dx-1,bx+dx+1,top,top,bz+dz-1,bz+dz+1,"snow")
            put(bx+dx,top+1,bz+dz,"oak_leaves")
    for yy in range(top+4,top+17,3):
        put(bx,yy,bz,"sea_lantern" if yy%2 else "iron_bars")
    put(bx,top+18,bz,"amethyst_block")
# Christmas baubles and gift plinths around central green.
for px,pz in [(96,96),(176,96),(96,178),(176,178)]:
    cub(px-3,px+3,7,11,pz-3,pz+3,"red_concrete")
    cub(px-4,px+4,6,6,pz-4,pz+4,"gold_block")
    cub(px-1,px+1,12,14,pz-1,pz+1,"gold_block")
    put(px,15,pz,"sea_lantern")
# Seating, lamp posts, signs' physical frames along the promenades.
for z in range(32,244,16):
    for x in (112,160):
        cub(x-2,x+2,6,7,z-1,z+1,"dark_prismarine")
        cub(x,x,8,13,z,z,"iron_bars")
        put(x,14,z,"lantern")
for x in range(32,242,16):
    for z in (112,160):
        cub(x-2,x+2,6,7,z-1,z+1,"dark_prismarine")
        cub(x,x,8,13,z,z,"iron_bars")
        put(x,14,z,"lantern")
# Raised green/cyan trim around perimeter and snowy balustrade.
for x in range(12,261,4):
    for z in (12,262):
        put(x,6,z,"mossy_stone_bricks");put(x,7,z,"snow")
for z in range(12,263,4):
    for x in (12,260):
        put(x,6,z,"mossy_stone_bricks");put(x,7,z,"snow")

# VERTICAL EXPANSION: upper galleries, lantern crowns, buttresses and roof gardens.
# Second-storey wings on the four mode halls create a genuinely multi-level silhouette.
for hx,hz,wall,roof in [
    (67,67,"lime_concrete","dark_prismarine"),
    (205,67,"green_concrete","oxidized_copper"),
    (67,207,"green_concrete","dark_prismarine"),
    (205,207,"lime_concrete","oxidized_copper")
]:
    box_shell(hx,hz,18,15,31,18,wall,roof)
    # Upper clerestory glazing and corner buttresses.
    for dx in (-13,-7,0,7,13):
        for dz in (-12,12):
            cub(hx+dx,hx+dx,35,45,hz+dz,hz+dz,"light_blue_stained_glass")
    for dx in (-15,15):
        for dz in (-12,12):
            cub(hx+dx-1,hx+dx+1,29,54,hz+dz-1,hz+dz+1,"quartz_pillar")
    # Roof terrace balustrade and planted corners.
    cub(hx-19,hx+19,50,51,hz-16,hz+16,"dark_prismarine")
    for dx in (-14,14):
        for dz in (-11,11):
            cub(hx+dx-2,hx+dx+2,52,54,hz+dz-2,hz+dz+2,"moss_block")
            put(hx+dx,55,hz+dz,"sea_lantern")
# Add second-level belvederes to the event and information pavilions.
for hx,hz,wall,roof in [
    (136,42,"emerald_block","oxidized_copper"),
    (136,232,"lime_concrete","dark_prismarine")
]:
    box_shell(hx,hz,23,13,34,20,wall,roof)
    for dx in (-17,-9,0,9,17):
        cub(hx+dx-1,hx+dx+1,56,58,hz-10,hz+10,"cyan_concrete")
        cub(hx+dx,hx+dx,59,68,hz-10,hz+10,"iron_bars")
        put(hx+dx,69,hz,"sea_lantern")
# Taller landmark towers: broad stepped bases, illuminated shafts, balconies and crowns.
for tx,tz in [(18,18),(254,18),(18,256),(254,256),(136,16),(136,258),(16,137),(256,137)]:
    cub(tx-8,tx+8,54,57,tz-8,tz+8,"polished_andesite")
    for y in range(58,88):
        # Four corner columns and alternating inset glass faces.
        for dx,dz in [(-5,-5),(5,-5),(-5,5),(5,5)]:
            put(tx+dx,y,tz+dz,"quartz_pillar")
        if y%6 in (0,1):
            cub(tx-4,tx+4,y,y,tz-4,tz-4,"cyan_stained_glass")
            cub(tx-4,tx+4,y,y,tz+4,tz+4,"light_blue_stained_glass")
            cub(tx-4,tx-4,y,y,tz-3,tz+3,"cyan_stained_glass")
            cub(tx+4,tx+4,y,y,tz-3,tz+3,"light_blue_stained_glass")
    for y in (64,73,82,88):
        ring(tx,tz,8,y,"dark_prismarine",6)
        ring(tx,tz,5,y+1,"green_concrete",4)
    cub(tx-7,tx+7,89,92,tz-7,tz+7,"oxidized_copper")
    cub(tx-5,tx+5,93,97,tz-5,tz+5,"cyan_concrete")
    cub(tx-2,tx+2,98,102,tz-2,tz+2,"sea_lantern")
    cub(tx-1,tx+1,103,111,tz-1,tz+1,"iron_bars")
    put(tx,112,tz,"amethyst_block")
# Four monumental stair towers at the plaza approaches, with open arch portals.
for tx,tz in [(136,78),(136,196),(77,137),(195,137)]:
    cub(tx-8,tx+8,6,8,tz-8,tz+8,"dark_prismarine")
    for dx in (-6,6):
        for dz in (-6,6):
            cub(tx+dx-1,tx+dx+1,9,61,tz+dz-1,tz+dz+1,"quartz_pillar")
    for y in range(18,60,8):
        cub(tx-8,tx+8,y,y+1,tz-8,tz+8,"polished_andesite")
        cub(tx-6,tx+6,y+2,y+2,tz-6,tz+6,"cyan_concrete")
    cub(tx-9,tx+9,62,65,tz-9,tz+9,"dark_prismarine")
    cub(tx-6,tx+6,66,69,tz-6,tz+6,"oxidized_copper")
    cub(tx-2,tx+2,70,77,tz-2,tz+2,"sea_lantern")
    put(tx,78,tz,"amethyst_block")
# Vertical Christmas light strings between high landmarks and the central avenues.
for tx,tz in [(18,18),(254,18),(18,256),(254,256)]:
    for y in range(12,82,3):
        put(tx,y,tz,"sea_lantern")
    line(tx,tz,136,137,7,"cyan_concrete",1)
# Multi-tier central plaza obelisks and raised garden terraces.
for tx,tz in [(101,137),(171,137),(136,102),(136,172)]:
    ring(tx,tz,9,6,"moss_block",7)
    ring(tx,tz,6,7,"smooth_quartz",5)
    cub(tx-3,tx+3,8,12,tz-3,tz+3,"dark_prismarine")
    cub(tx-2,tx+2,13,31,tz-2,tz+2,"quartz_pillar")
    for y in range(16,31,4):
        ring(tx,tz,5,y,"cyan_concrete",4)
    cub(tx-4,tx+4,32,34,tz-4,tz+4,"oxidized_copper")
    cub(tx-2,tx+2,35,42,tz-2,tz+2,"sea_lantern")
    put(tx,43,tz,"amethyst_block")
# Interior floors, balcony bands and stair-like stepped seating inside major halls.
for hx,hz in [(67,67),(205,67),(67,207),(205,207),(136,42),(136,232)]:
    for y in (15,24,33,42):
        cub(hx-14,hx+14,y,y,hz-12,hz+12,"polished_andesite")
        for dx in range(-12,13,4):
            put(hx+dx,y+1,hz-12,"sea_lantern")
            put(hx+dx,y+1,hz+12,"sea_lantern")
    for step in range(12):
        cub(hx-12+step,hx-9+step,6+step,6+step,hz+8,hz+12,"smooth_quartz")
# Additional layered roof cornices and snow-highlighted parapets.
for hx,hz,rx,rz,yy in [
    (67,67,18,15,51),(205,67,18,15,51),(67,207,18,15,51),(205,207,18,15,51),
    (136,42,23,13,57),(136,232,23,13,57)
]:
    cub(hx-rx-2,hx+rx+2,yy,yy+1,hz-rz-2,hz+rz+2,"dark_prismarine")
    cub(hx-rx,hx+rx,yy+2,yy+2,hz-rz,hz+rz,"snow_block")
    for dx in range(-rx,rx+1,4):
        put(hx+dx,yy+3,hz-rz,"sea_lantern")
        put(hx+dx,yy+3,hz+rz,"sea_lantern")


# PREMIUM DETAIL PASS: layered facades, structural rhythm, glass galleries and public-space dressing.
# Palette additions are intentionally full block states for broad version compatibility.
EXTRA = [
 "minecraft:prismarine_bricks","minecraft:dark_oak_log","minecraft:oak_planks",
 "minecraft:spruce_planks","minecraft:birch_planks","minecraft:glass",
 "minecraft:cyan_terracotta","minecraft:green_terracotta","minecraft:white_terracotta",
 "minecraft:yellow_concrete","minecraft:orange_concrete","minecraft:magenta_glazed_terracotta",
 "minecraft:cut_copper","minecraft:exposed_copper","minecraft:waxed_oxidized_copper",
 "minecraft:polished_blackstone_bricks","minecraft:cracked_stone_bricks",
 "minecraft:chiseled_quartz_block","minecraft:quartz_slab","minecraft:stone_brick_wall",
 "minecraft:mossy_stone_brick_wall","minecraft:flowering_azalea_leaves",
 "minecraft:azalea_leaves","minecraft:fern","minecraft:large_fern",
 "minecraft:glow_lichen","minecraft:scaffolding","minecraft:bell",
 "minecraft:chest","minecraft:crafting_table","minecraft:lectern",
 "minecraft:composter","minecraft:hay_block","minecraft:blue_ice",
 "minecraft:lightning_rod","minecraft:golden_carrot"
]
for nm in EXTRA:
    if nm not in P:
        P[nm]=len(P)
        NAMES.append(nm)
# Decorative façade system: pilasters, inset panels, window mullions, cornices and hanging lamps.
def facade_detail(cx0,cz0,rx,rz,base,top,accent="cyan_concrete"):
    for side in (-1,1):
        xx=cx0+side*rx
        for zoff in range(-rz+4,rz,8):
            cub(xx-1,xx+1,base+2,top-1,cz0+zoff-1,cz0+zoff+1,"quartz_pillar")
            for yy in range(base+5,top-2,7):
                put(xx+side,yy,cz0+zoff,accent)
    for side in (-1,1):
        zz=cz0+side*rz
        for xoff in range(-rx+4,rx,8):
            cub(cx0+xoff-1,cx0+xoff+1,base+2,top-1,zz-1,zz+1,"quartz_pillar")
            for yy in range(base+5,top-2,7):
                put(cx0+xoff,yy,zz+side,accent)
    for yy in (base+3,top-2):
        cub(cx0-rx-2,cx0+rx+2,yy,yy+1,cz0-rz-2,cz0+rz+2,"prismarine_bricks")
    for xoff in range(-rx+5,rx-3,10):
        for zside in (-1,1):
            cub(cx0+xoff-2,cx0+xoff+2,base+4,top-4,cz0+zside*rz,cz0+zside*rz,"glass")
            for yy in range(base+4,top-3,5):
                put(cx0+xoff,yy,cz0+zside*rz,"cyan_concrete")
    # Suspended entrance lanterns and engraved-looking corner medallions.
    for xoff in (-rx+4,rx-4):
        for zoff in (-rz+4,rz-4):
            cub(cx0+xoff-1,cx0+xoff+1,top,top+3,cz0+zoff-1,cz0+zoff+1,"chain")
            put(cx0+xoff,top-1,cz0+zoff,"sea_lantern")
            put(cx0+xoff,top+4,cz0+zoff,"lantern")
# Apply the detailing to every principal public building.
for args in [
 (67,67,24,21,5,26,"cyan_concrete"),
 (205,67,24,21,5,26,"lime_concrete"),
 (67,207,24,21,5,26,"cyan_concrete"),
 (205,207,24,21,5,26,"lime_concrete"),
 (136,42,30,18,5,30,"cyan_concrete"),
 (136,232,30,18,5,28,"lime_concrete"),
 (237,137,18,28,5,23,"cyan_concrete"),
 (35,137,18,28,5,23,"lime_concrete")
]:
    facade_detail(*args)
# Add deep roof profiles and layered corner pavilions to the mode halls.
for hx,hz in [(67,67),(205,67),(67,207),(205,207)]:
    for y,rad,mat in [(54,21,"prismarine_bricks"),(56,19,"oxidized_copper"),(58,16,"dark_prismarine")]:
        ring(hx,hz,rad,y,mat,rad-2)
    for dx in (-16,-8,0,8,16):
        for dz in (-13,13):
            cub(hx+dx-1,hx+dx+1,52,59,hz+dz-1,hz+dz+1,"quartz_pillar")
            put(hx+dx,60,hz+dz,"sea_lantern")
    # A glazed lantern cupola, with a stepped crown.
    cub(hx-8,hx+8,59,59,hz-8,hz+8,"dark_prismarine")
    cub(hx-6,hx+6,60,65,hz-6,hz+6,"light_blue_stained_glass")
    cub(hx-8,hx+8,66,68,hz-8,hz+8,"oxidized_copper")
    cub(hx-4,hx+4,69,73,hz-4,hz+4,"sea_lantern")
    put(hx,74,hz,"amethyst_block")
# Event and community pavilions receive lantern domes and roof gardens.
for hx,hz in [(136,42),(136,232)]:
    for r,y,mat in [(19,59,"prismarine_bricks"),(15,62,"oxidized_copper"),(11,65,"dark_prismarine"),(7,68,"cyan_concrete")]:
        ring(hx,hz,r,y,mat,r-2)
    for angle in range(0,360,45):
        q=math.radians(angle)
        px=round(hx+16*math.cos(q));pz=round(hz+16*math.sin(q))
        cub(px-1,px+1,58,66,pz-1,pz+1,"quartz_pillar")
        put(px,67,pz,"sea_lantern")
    cub(hx-4,hx+4,69,74,hz-4,hz+4,"light_blue_stained_glass")
    cub(hx-2,hx+2,75,80,hz-2,hz+2,"sea_lantern")
    put(hx,81,hz,"amethyst_block")
# Glass skybridges connect upper district roofs without turning the lobby into floating islands.
# They are supported at both ends and run over the planted avenues.
for x1,x2,z in [(91,181,67),(91,181,207)]:
    cub(x1,x2,48,49,z-3,z+3,"dark_prismarine")
    cub(x1,x2,50,50,z-2,z+2,"light_blue_stained_glass")
    for x in range(x1,x2+1,6):
        cub(x,x,51,54,z-3,z+3,"quartz_pillar")
        put(x,55,z,"sea_lantern")
    for x in (x1,x2):
        cub(x-2,x+2,46,56,z-5,z+5,"prismarine_bricks")
for z1,z2,x in [(91,183,67),(91,183,205)]:
    cub(x-3,x+3,48,49,z1,z2,"dark_prismarine")
    cub(x-2,x+2,50,50,z1,z2,"cyan_stained_glass")
    for z in range(z1,z2+1,6):
        cub(x-3,x+3,51,54,z,z,"quartz_pillar")
        put(x,55,z,"sea_lantern")
    for z in (z1,z2):
        cub(x-5,x+5,46,56,z-2,z+2,"prismarine_bricks")
# Grand entry stair, split landings, balustrades and flanking garden walls.
for side in (-1,1):
    xbase=136+side*31
    for step in range(18):
        y=5+step
        z=257-step*2
        cub(xbase-5,xbase+5,y,y,z-1,z+1,"smooth_quartz")
        put(xbase-side*7,y+1,z,"sea_lantern")
    for y in range(7,38,3):
        cub(xbase+side*9,xbase+side*10,y,y+2,226,260,"stone_brick_wall")
        put(xbase+side*9,y+3,243,"lantern")
# Decorative bridges and archways along the north/south and east/west promenades.
for z in (91,183):
    for x in range(104,169,8):
        cub(x-1,x+1,7,25,z-1,z+1,"quartz_pillar")
        cub(x-3,x+3,26,28,z-2,z+2,"dark_prismarine")
        put(x,29,z,"sea_lantern")
for x in (91,181):
    for z in range(104,169,8):
        cub(x-1,x+1,7,25,z-1,z+1,"quartz_pillar")
        cub(x-2,x+2,26,28,z-3,z+3,"dark_prismarine")
        put(x,29,z,"sea_lantern")
# Dense but deliberate streetscape: planter benches, bollards, lamp standards and notice plinths.
for z in range(24,252,12):
    for x in (108,164):
        cub(x-3,x+3,6,7,z-2,z+2,"spruce_planks")
        cub(x-2,x+2,8,9,z-1,z+1,"moss_block")
        for dx in (-3,3):
            cub(x+dx,x+dx,6,10,z-2,z+2,"quartz_pillar")
        cub(x,x,10,16,z,z,"iron_bars")
        put(x,17,z,"lantern")
for x in range(24,252,12):
    for z in (108,164):
        cub(x-3,x+3,6,7,z-2,z+2,"spruce_planks")
        cub(x-2,x+2,8,9,z-1,z+1,"moss_block")
        cub(x,x,10,16,z,z,"iron_bars")
        put(x,17,z,"lantern")
# Four themed garden courts with layered beds, pergolas, greenhouses and water channels.
for gx,gz in [(34,34),(238,34),(34,240),(238,240)]:
    for r,y,mat in [(20,5,"moss_block"),(16,6,"polished_diorite"),(12,7,"prismarine_bricks")]:
        ring(gx,gz,r,y,mat,r-2)
    # greenhouse pavilion
    cub(gx-7,gx+7,8,8,gz-7,gz+7,"spruce_planks")
    for xx in (gx-7,gx+7):
        for zz in (gz-7,gz+7):
            cub(xx,xx,9,18,zz,zz,"quartz_pillar")
    cub(gx-6,gx+6,10,17,gz-7,gz-7,"light_blue_stained_glass")
    cub(gx-6,gx+6,10,17,gz+7,gz+7,"light_blue_stained_glass")
    cub(gx-7,gx-7,10,17,gz-6,gz+6,"cyan_stained_glass")
    cub(gx+7,gx+7,10,17,gz-6,gz+6,"cyan_stained_glass")
    cub(gx-8,gx+8,18,19,gz-8,gz+8,"dark_prismarine")
    cub(gx-5,gx+5,20,20,gz-5,gz+5,"glass")
    for dx in (-4,4):
        for dz in (-4,4):
            cub(gx+dx-1,gx+dx+1,9,11,gz+dz-1,gz+dz+1,"moss_block")
            put(gx+dx,12,gz+dz,"sea_lantern")
    # water rills and planted beds
    for dx in range(-15,16,5):
        cub(gx+dx,gx+dx,8,8,gz-10,gz-8,"water")
        cub(gx+dx-1,gx+dx+1,8,8,gz+9,gz+11,"moss_block")
# More mature tree canopy variation and seasonal ornaments on the promenade.
for tx,tz in [(22,70),(250,70),(22,204),(250,204),(70,22),(202,22),(70,252),(202,252)]:
    spruce(tx,tz,5,19,7)
    for ang in range(0,360,60):
        q=math.radians(ang)
        px=round(tx+5*math.cos(q));pz=round(tz+5*math.sin(q))
        put(px,20,pz,"red_wool")
        put(px,21,pz,"gold_block")
# Detailed central Christmas-tree ornaments, tier bands and a starburst crown.
for y in range(15,47,4):
    r=max(2,13-(y-10)//3)
    ring(cx,cz,r,y,"dark_oak_leaves",max(1,r-1))
    for ang in range(0,360,30):
        q=math.radians(ang)
        px=round(cx+(r+1)*math.cos(q));pz=round(cz+(r+1)*math.sin(q))
        put(px,y,pz,"red_wool" if ang%60==0 else "gold_block")
        if ang%90==0: put(px,y+1,pz,"sea_lantern")
for ang in range(0,360,45):
    q=math.radians(ang)
    put(cx+round(3*math.cos(q)),48,cz+round(3*math.sin(q)),"glowstone")
    put(cx+round(5*math.cos(q)),47,cz+round(5*math.sin(q)),"gold_block")
# A formal arrival forecourt with patterned medallions and low retaining walls.
for x in range(96,177,8):
    for z in (248,266):
        cub(x-2,x+2,5,7,z-2,z+2,"prismarine_bricks")
        put(x,8,z,"sea_lantern")
for z in range(246,268,4):
    for x in (94,178):
        cub(x,x,5,9,z,z,"quartz_pillar")
        put(x,10,z,"lantern")
# Repeated architectural trim around tower shafts; all towers remain within the 132-block selection.
for tx,tz in [(18,18),(254,18),(18,256),(254,256),(136,16),(136,258),(16,137),(256,137)]:
    for y in range(60,112,4):
        ring(tx,tz,7,y,"prismarine_bricks",6)
        ring(tx,tz,4,y+1,"cyan_concrete",3)
    for angle in range(0,360,45):
        q=math.radians(angle)
        px=round(tx+6*math.cos(q));pz=round(tz+6*math.sin(q))
        for y in range(65,108,8):
            put(px,y,pz,"sea_lantern")
# Add subtle blockwork variation to large flat plaza bands, preventing monotonous surfaces.
for z in range(12,263,6):
    for x in range(12,261,6):
        if (x*7+z*11)%5==0 and ((x-cx)**2+(z-cz)**2)<52**2:
            put(x,6,z,"calcite")
        elif (x*3+z*5)%11==0 and min(x,272-x,z,274-z)>12:
            put(x,5,z,"moss_block")

# Encode palette and Sponge NBT v2. BlockData uses varints, one byte per palette index.
def nname(s):
    raw=s.encode();return struct.pack(">H",len(raw))+raw
def tag(t,n,p): return bytes([t])+nname(n)+p
def itag(n,v): return tag(3,n,struct.pack(">i",v))
def stag(n,v): return tag(2,n,struct.pack(">h",v))
def barray(n,v): return tag(7,n,struct.pack(">i",len(v))+v)
def iarray(n,vals): return tag(11,n,struct.pack(">i",len(vals))+b"".join(struct.pack(">i",v) for v in vals))
pal=bytearray()
for name,idx in P.items(): pal+=tag(3,name,struct.pack(">i",idx))
pal.append(0)
# palette max <128, so all indices are valid single-byte varints.
blockdata=A.reshape(-1).tobytes()
root=bytearray()
root+=itag("Version",2)+itag("DataVersion",4903)
root+=stag("Width",W)+stag("Height",H)+stag("Length",L)
root+=itag("PaletteMax",len(NAMES))
root+=tag(10,"Palette",bytes(pal))
root+=barray("BlockData",blockdata)
root+=iarray("Offset",[0,0,0])
root.append(0)
raw=b"\x0a"+nname("Schematic")+bytes(root)
OUT.parent.mkdir(parents=True,exist_ok=True)
OUT.write_bytes(gzip.compress(raw,compresslevel=6))
occupied=int(np.count_nonzero(A))
print(f"Created {OUT}")
print(f"Dimensions: {W} x {H} x {L}")
print(f"Palette entries: {len(NAMES)}")
print(f"Non-air blocks: {occupied:,}")
print(f"Raw block volume: {A.size:,}; BlockData bytes: {len(blockdata):,}")
print(f"Compressed size: {OUT.stat().st_size:,} bytes")
