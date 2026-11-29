import cadquery as cq

# Step 1: Create the main body (large cylinder)
cyl1_diameter = 0.470339
cyl1_height = 0.75
cylinder1 = cq.Workplane("XY").circle(cyl1_diameter/2).extrude(cyl1_height)

# Step 2: Calculate position for cylinder2 (on bottom face, offset in Y)
cyl2_diameter = 0.152542
cyl2_height = 0.082627
padding = 0.247881
y_offset = -((cyl1_diameter/2) - (cyl2_diameter/2) - padding)

# Step 3: Add second cylinder at calculated position (on bottom face of main cylinder)
cylinder2 = (
    cq.Workplane("XY")
    .center(0, y_offset)
    .circle(cyl2_diameter/2)
    .extrude(cyl2_height)
)
# Position cylinder2 on bottom face of cylinder1
cylinder2 = cylinder2.translate((0, 0, 0))  # already on XY plane at Z=0

# Step 4: Position for cylinder3 (on top of cylinder2, concentric)
cyl3_diameter = 0.075981
cyl3_height = 0.190678

# Step 5: Create third cylinder, concentric with cylinder2, on top of cylinder2
cylinder3 = (
    cq.Workplane("XY")
    .center(0, y_offset)
    .circle(cyl3_diameter/2)
    .extrude(cyl3_height)
)
# Move cylinder3 up to sit on top of cylinder2
cylinder3 = cylinder3.translate((0, 0, cyl2_height))

# Combine all parts
assembly = (
    cylinder1
    .union(cylinder2)
    .union(cylinder3)
)

# Step 6: Rotate assembly -90 degrees about Y axis (CadQuery uses degrees)
assembly = assembly.rotate((0,0,0), (0,1,0), -90)

# Export the result
assembly.val().exportStl("Const.stl")