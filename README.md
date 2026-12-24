# HarshUnlimited Schematic Generator

A GitHub Actions-based generator for Minecraft Sponge Schematic v2 files.

## Generate Module 02

1. Open **Actions** in this repository.
2. Select **Generate Minecraft Schematics**.
3. Click **Run workflow**.
4. Choose `module_02` and run it.
5. Download the `HarshUnlimited-schematics` artifact from the completed workflow.

## Module 02 placement

The generated file is:

`HarshUnlimited_02_Fantasy_Crystal_Underside.schem`

It is a 299 × 60 × 299 block schematic using Minecraft 26.2 data version 4903.

**Intended WorldEdit paste origin:** `-149 30 -149`

Stand at the intended origin and use:

```text
//schem load HarshUnlimited_02_Fantasy_Crystal_Underside
//paste -a
```

The `-a` flag is essential: it ignores air in the schematic so empty portions do not erase the existing island foundation.

## Safety notes

- Back up the lobby world before pasting.
- Test in a copy/test world first.
- Confirm the existing foundation's underside Y profile before production paste. The generator's current attachment profile is an approximation based on the initial lobby plan.
- The schematic contains decorative blocks only. It does not configure WorldGuard, NPCs, portals, crates, or server mechanics.
- WorldEdit must support your Paper/Minecraft version and Sponge schematic v2.

## Generator

Pure Python; no third-party packages are required. The workflow creates the schematic and publishes it as a downloadable GitHub Actions artifact.