import cadquery as cq
from math import radians

# Dimensions
cyl1_diam = 0.470339
cyl1_height = 0.75

cyl2_diam = 0.152542
cyl2_height = 0.082627

cyl3_diam = 0.075981
cyl3_height = 0.190678

padding = 0.247881

# Step 1: Create the large base cylinder (main body)
base = cq.Workplane("XY").circle(cyl1_diam / 2).extrude(cyl1_height)

# Step 2: Calculate offset for the smaller cylinder (from center along Y)
offset_y = -((cyl1_diam / 2) - (cyl2_diam / 2) - padding)

# Step 3: Add the second smaller cylinder, attached to one base and offset in Y
cyl2 = (
    cq.Workplane("XY")
    .center(0, offset_y)
    .circle(cyl2_diam / 2)
    .extrude(cyl2_height)
)

# Step 4: Add the third, smallest cylinder, concentric with the second and on top of it
# Its base is at the top of the second cylinder
cyl3 = (
    cq.Workplane("XY")
    .center(0, offset_y)
    .workplane(offset=cyl2_height)
    .circle(cyl3_diam / 2)
    .extrude(cyl3_height)
)

# Step 5: Union all parts together
assembly = base.union(cyl2).union(cyl3)

# Step 6: Rotate the entire assembly by -90 degrees around the Y axis
assembly = assembly.rotate((0,0,0), (0,1,0), -90)

# Export as STL
assembly.val().exportStl("Const.stl")