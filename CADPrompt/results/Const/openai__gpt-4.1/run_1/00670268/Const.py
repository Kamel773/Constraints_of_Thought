import cadquery as cq

# Parameters
cylinder1_height = 0.75
cylinder1_diameter = 0.470339

cylinder2_height = 0.082627  # 1/8 of cylinder1_height
cylinder2_diameter = 0.152542  # 1/4 of cylinder1_diameter

cylinder3_height = 0.190678  # 2 * cylinder2_height
cylinder3_diameter = 0.075981  # 1/2 of cylinder2_diameter

# Offset from the edge of the main cylinder to the center of the protruding cylinders
padding = 0.247881

# Derived positions
# The radial offset from the center to the center of the second cylinder
main_radius = cylinder1_diameter / 2
cylinder2_offset = main_radius - padding

# 1. Create the main large cylinder
cylinder1 = cq.Workplane("XY").circle(main_radius).extrude(cylinder1_height)

# 2. Create the second, smaller cylinder offset from the center, on the bottom base of cylinder1
# We'll offset along the X axis for simplicity
cylinder2_center_x = cylinder2_offset
cylinder2 = (
    cq.Workplane("XY")
    .transformed(offset=(cylinder2_center_x, 0, 0))
    .circle(cylinder2_diameter/2)
    .extrude(cylinder2_height)
)

# 3. Create the third, even smaller cylinder, concentric with cylinder2, starting from the top face of cylinder2
cylinder3 = (
    cq.Workplane("XY")
    .transformed(offset=(cylinder2_center_x, 0, cylinder2_height))
    .circle(cylinder3_diameter/2)
    .extrude(cylinder3_height)
)

# 4. Union all three cylinders
assembly = cylinder1.union(cylinder2).union(cylinder3)

# 5. Rotate the assembly by -90 degrees around the Y axis
assembly = assembly.rotate((0,0,0), (0,1,0), -90)

# 6. Export
assembly.val().exportStl("Const.stl")