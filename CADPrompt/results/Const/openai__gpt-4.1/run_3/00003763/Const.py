import cadquery as cq

# Step 1: Create the first (main) cylinder
cyl1_height = 0.248985
cyl1_diameter = 0.192096
cyl1_radius = cyl1_diameter / 2
cyl1 = cq.Workplane("XY").circle(cyl1_radius).extrude(cyl1_height)

# Step 2: Create the second, narrower cylinder attached to the base of the first
cyl2_height = 0.220645
cyl2_diameter = 0.13302
cyl2_radius = cyl2_diameter / 2
# Attach to base of cyl1 (z=0)
cyl2 = (
    cq.Workplane("XY")
    .circle(cyl2_radius)
    .extrude(cyl2_height)
)
# Union the two cylinders
assembly = cyl1.union(cyl2)

# Step 3: Create the third, wider and shorter cylinder attached to the top of the second
cyl3_height = 0.070261
cyl3_diameter = 0.250707
cyl3_radius = cyl3_diameter / 2
# Attach to the top of cyl2 (z = cyl2_height)
cyl3 = (
    cq.Workplane("XY")
    .workplane(offset=cyl2_height)
    .circle(cyl3_radius)
    .extrude(cyl3_height)
)
# Union with assembly
assembly = assembly.union(cyl3)

# Step 4: Create the central cut-out through the entire length
hole_height = cyl1_height + cyl2_height + cyl3_height  # 0.539891
hole_diameter = 0.098666
hole_radius = hole_diameter / 2
# The cut-out should start from the base (z=0) and go through the total height
hole = (
    cq.Workplane("XY")
    .circle(hole_radius)
    .extrude(hole_height)
)
# Cut the hole from the assembly
result = assembly.cut(hole)

# Export as STL
result.val().exportStl("Const.stl")