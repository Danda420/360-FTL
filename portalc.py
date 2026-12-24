#!/usr/bin/env python3
import sys

def calc_overworld(x_target: int, z_target: int, x_entry: int | None = None, z_entry: int | None = None):
    ow_x_min, ow_x_max = x_target * 8, x_target * 8 + 7
    ow_z_min, ow_z_max = z_target * 8, z_target * 8 + 7

    # Center a 2-wide portal interior inside the 8x8 target footprint
    if x_entry is not None and z_entry is not None and z_target != z_entry:
        p1 = (x_target * 8 + 3, z_target * 8 + 3)
        p2 = (x_target * 8 + 3, z_target * 8 + 4)
    else:
        p1 = (x_target * 8 + 3, z_target * 8 + 3)
        p2 = (x_target * 8 + 4, z_target * 8 + 3)

    print(f"Nether target (unloaded half) : ({x_target}, {z_target}) [Chunk ({x_target // 16}, {z_target // 16})]")
    if x_entry is not None and z_entry is not None:
        if (x_entry // 16, z_entry // 16) == (x_target // 16, z_target // 16):
            print("WARNING: Entry and target coordinates are in the SAME chunk!")
        print(f"Nether entry (loaded half)    : ({x_entry}, {z_entry}) [Chunk ({x_entry // 16}, {z_entry // 16})]")

    print(f"Valid Overworld X range       : {ow_x_min} to {ow_x_max}")
    print(f"Valid Overworld Z range       : {ow_z_min} to {ow_z_max}")
    print(f"Recommended OW portal blocks  : {p1[0]}, {p1[1]}  to  {p2[0]}, {p2[1]}")

if __name__ == "__main__":
    args = [int(a) for a in sys.argv[1:]]
    if len(args) == 2:
        calc_overworld(args[0], args[1])
    elif len(args) == 4:
        # Usage: ./portal_coords.py <x_entry> <z_entry> <x_target> <z_target>
        calc_overworld(args[2], args[3], args[0], args[1])
    else:
        print("Usage:")
        print("  portal_coords.py <x_target> <z_target>")
        print("  portal_coords.py <x_entry> <z_entry> <x_target> <z_target>")
        sys.exit(1)