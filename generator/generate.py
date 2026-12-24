#!/usr/bin/env python3
"""Generate HarshUnlimited Module 02 as a Sponge Schematic v2 file.

Coordinates inside the schematic:
  X: -149..149
  Z: -149..149
  Y: 30..89

The decorative forms are placed below an approximate underside profile.
Empty schematic cells are intentional; paste with WorldEdit //paste -a.
"""
from __future__ import annotations

import gzip
import math
import random
import struct
from pathlib import Path

SEED = 260224
WIDTH = LENGTH = 299
HEIGHT = 60
MIN_X = MIN_Z = -149
MIN_Y = 30
RADIUS = 148
OUT = Path("output/HarshUnlimited_02_Fantasy_Crystal_Underside.schem")

PALETTE = [
    "minecraft:air",
    "minecraft:stone",
    "minecraft:deepslate",
    "minecraft:polished_deepslate",
    "minecraft:cobbled_deepslate",
    "minecraft:andesite",
    "minecraft:calcite",
    "minecraft:amethyst_block",
    "minecraft:purple_stained_glass",
    "minecraft:cyan_stained_glass",
    "minecraft:prismarine",
    "minecraft:dark_prismarine",
    "minecraft:sea_lantern",
    "minecraft:glowstone",
    "minecraft:packed_ice",
]
P = {name: i for i, name in enumerate(PALETTE)}


class NBT:
    @staticmethod
    def name(value: str) -> bytes:
        raw = value.encode("utf-8")
        return struct.pack(">H", len(raw)) + raw

    @classmethod
    def tag(cls, tag_type: int, name: str, payload: bytes) -> bytes:
        return bytes([tag_type]) + cls.name(name) + payload

    @classmethod
    def int_tag(cls, name: str, value: int) -> bytes:
        return cls.tag(3, name, struct.pack(">i", value))

    @classmethod
    def short_tag(cls, name: str, value: int) -> bytes:
        return cls.tag(2, name, struct.pack(">h", value))

    @classmethod
    def byte_array(cls, name: str, value: bytes) -> bytes:
        return cls.tag(7, name, struct.pack(">i", len(value)) + value)

    @classmethod
    def int_array(cls, name: str, values: list[int]) -> bytes:
        payload = struct.pack(">i", len(values))
        payload += b"".join(struct.pack(">i", v) for v in values)
        return cls.tag(11, name, payload)


class Builder:
    def __init__(self) -> None:
        self.blocks = bytearray(WIDTH * HEIGHT * LENGTH)

    def put(self, x: int, y: int, z: int, block: str) -> None:
        if not (MIN_X <= x < MIN_X + WIDTH):
            return
        if not (MIN_Z <= z < MIN_Z + LENGTH):
            return
        if not (MIN_Y <= y < MIN_Y + HEIGHT):
            return
        index = ((y - MIN_Y) * LENGTH + (z - MIN_Z)) * WIDTH + (x - MIN_X)
        self.blocks[index] = P[block]

    @staticmethod
    def underside_y(radius: float) -> int:
        # Approximate underside profile: centre Y=63, outer edge Y=88.
        return 63 + int(25 * (radius / RADIUS) ** 2)

    def rocky_masses(self, rng: random.Random) -> None:
        for _ in range(210):
            angle = rng.random() * math.tau
            radius = rng.uniform(16, 139)
            cx = round(math.cos(angle) * radius)
            cz = round(math.sin(angle) * radius)
            start = self.underside_y(radius) - 1
            wx, wz = rng.randint(3, 9), rng.randint(3, 8)
            drop = rng.randint(6, 18)
            for dy in range(drop):
                scale = max(0.12, 1 - 0.84 * dy / max(1, drop - 1))
                rx, rz = max(1, int(wx * scale)), max(1, int(wz * scale))
                for dz in range(-rz, rz + 1):
                    for dx in range(-rx, rx + 1):
                        if (dx / (rx + .25)) ** 2 + (dz / (rz + .25)) ** 2 <= 1.2:
                            if rng.random() < .84:
                                block = rng.choices(
                                    ["minecraft:stone", "minecraft:deepslate",
                                     "minecraft:cobbled_deepslate", "minecraft:andesite",
                                     "minecraft:polished_deepslate"],
                                    [30, 35, 18, 10, 7],
                                )[0]
                                self.put(cx + dx, start - dy, cz + dz, block)

    def stalactites(self, rng: random.Random) -> None:
        for _ in range(115):
            angle = rng.random() * math.tau
            radius = rng.uniform(10, 141)
            cx, cz = round(math.cos(angle) * radius), round(math.sin(angle) * radius)
            start = self.underside_y(radius) - 1
            length, base_radius = rng.randint(8, 27), rng.randint(1, 3)
            for dy in range(length):
                rr = max(0, round(base_radius * (1 - dy / length)))
                for dz in range(-rr, rr + 1):
                    for dx in range(-rr, rr + 1):
                        if dx * dx + dz * dz <= rr * rr + 1:
                            block = ("minecraft:deepslate" if dy % 3
                                     else "minecraft:cobbled_deepslate")
                            self.put(cx + dx, start - dy, cz + dz, block)

    def crystals(self, rng: random.Random) -> None:
        centres: list[tuple[int, int, int]] = []
        for _ in range(48):
            angle = rng.random() * math.tau
            radius = rng.uniform(18, 132)
            cx, cz = round(math.cos(angle) * radius), round(math.sin(angle) * radius)
            attach = self.underside_y(radius) - 3
            length = rng.randint(7, 17)
            centres.append((cx, attach, cz))
            for dy in range(length):
                rr = max(0, round(2.5 * (1 - dy / length)))
                for dz in range(-rr, rr + 1):
                    for dx in range(-rr, rr + 1):
                        if abs(dx) + abs(dz) <= rr + 1:
                            self.put(cx + dx, attach - dy, cz + dz,
                                     "minecraft:amethyst_block")
            for _facet in range(9):
                fx, fz = cx + rng.randint(-4, 4), cz + rng.randint(-4, 4)
                fy = attach - rng.randint(2, max(3, length - 2))
                self.put(fx, fy, fz, rng.choice([
                    "minecraft:cyan_stained_glass",
                    "minecraft:purple_stained_glass",
                ]))
            self.put(cx, attach - 1, cz, "minecraft:sea_lantern")
            for side in (-1, 1):
                self.put(cx + side * 3, attach - 2, cz, "minecraft:prismarine")
                self.put(cx, attach - 3, cz + side * 3, "minecraft:dark_prismarine")

        for cx, attach, cz in centres[:18]:
            for ox, oz in [(-5, 0), (5, 0), (0, -5), (0, 5)]:
                self.put(cx + ox, attach - 4, cz + oz, "minecraft:sea_lantern")
                self.put(cx + ox, attach - 5, cz + oz, "minecraft:cyan_stained_glass")

    def ice_accents(self, rng: random.Random) -> None:
        for _ in range(170):
            angle = rng.random() * math.tau
            radius = rng.uniform(22, 142)
            x, z = round(math.cos(angle) * radius), round(math.sin(angle) * radius)
            start = self.underside_y(radius) - 2
            for dy in range(rng.randint(3, 9)):
                self.put(x, start - dy, z,
                         "minecraft:packed_ice" if dy % 2 == 0 else "minecraft:calcite")

    def make_schematic(self) -> bytes:
        palette_payload = bytearray()
        for block, index in P.items():
            palette_payload += NBT.tag(3, block, struct.pack(">i", index))
        palette_payload.append(0)

        # Palette has fewer than 128 entries, so each block index is one byte.
        block_data = bytes(self.blocks)
        root = bytearray()
        root += NBT.int_tag("Version", 2)
        root += NBT.int_tag("DataVersion", 4903)  # Minecraft Java 26.2
        root += NBT.short_tag("Width", WIDTH)
        root += NBT.short_tag("Height", HEIGHT)
        root += NBT.short_tag("Length", LENGTH)
        root += NBT.int_tag("PaletteMax", len(PALETTE))
        root += NBT.tag(10, "Palette", bytes(palette_payload))
        root += NBT.byte_array("BlockData", block_data)
        root += NBT.int_array("Offset", [0, 0, 0])
        root.append(0)  # End root compound

        raw = b"\x0a" + NBT.name("Schematic") + bytes(root)
        return gzip.compress(raw, compresslevel=6)


def main() -> None:
    rng = random.Random(SEED)
    builder = Builder()
    builder.rocky_masses(rng)
    builder.stalactites(rng)
    builder.crystals(rng)
    builder.ice_accents(rng)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    data = builder.make_schematic()
    OUT.write_bytes(data)
    occupied = sum(1 for block in builder.blocks if block != 0)
    print(f"Created {OUT}")
    print(f"Dimensions: {WIDTH} x {HEIGHT} x {LENGTH}")
    print(f"Non-air blocks: {occupied:,}")
    print(f"Compressed size: {len(data):,} bytes")
    print(f"DataVersion: 4903; Sponge Schematic v2; seed: {SEED}")


if __name__ == "__main__":
    main()
