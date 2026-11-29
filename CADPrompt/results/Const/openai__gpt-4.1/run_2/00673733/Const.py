import cadquery as cq

# Parameters
cyl_diameter = 0.249945
cyl_height = 0.75
cyl_translation_z = 0.125404
center_shift_y = -cyl_height / 2

# Step 1: Create the first cylinder
cylinder1 = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# Step 2: Create the second cylinder (for subtraction), shifted along Z
cylinder2 = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=cyl_translation_z)
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# Step 3: Subtract the second cylinder from the first
crescent = cylinder1.cut(cylinder2)

# Step 4: Translate down by half the width along Y
crescent = crescent.translate((0, center_shift_y, 0))

# Export to STL
crescent.val().exportStl("Const.stl")