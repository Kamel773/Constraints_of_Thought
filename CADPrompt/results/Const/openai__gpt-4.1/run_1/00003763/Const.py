import cadquery as cq

# Dimensions (all units as given)
cyl1_height = 0.248985
cyl1_diameter = 0.192096
cyl2_height = 0.220645
cyl2_diameter = 0.13302
cyl3_height = 0.070261
cyl3_diameter = 0.250707
cutout_height = cyl1_height + cyl2_height + cyl3_height  # 0.539891
cutout_diameter = 0.098666

# Step 1: Create the first cylinder (central body)
cyl1 = cq.Workplane("XY").circle(cyl1_diameter/2).extrude(cyl1_height)

# Step 2: Create the second, narrower cylinder
cyl2 = (
    cq.Workplane("XY")
    .circle(cyl2_diameter/2)
    .extrude(cyl2_height)
)

# Step 3: Attach the second cylinder to the base of the first
# (since both are built from the XY plane, we move cyl2 down so its bottom aligns with cyl1's bottom)
cyl2 = cyl2.translate((0, 0, 0))  # No translation needed; both have z=0 base

# Step 4: Create the third, wider and shorter cylinder
cyl3 = (
    cq.Workplane("XY")
    .circle(cyl3_diameter/2)
    .extrude(cyl3_height)
)

# Step 5: Attach the third cylinder to the top of the second cylinder
# Move cyl3 so its bottom sits on top of cyl2, which itself sits on base
cyl3 = cyl3.translate((0, 0, cyl2_height))

# Step 6: Union all cylinders
# cyl1 at z=0 (height cyl1_height),
# cyl2 at z=0 (height cyl2_height),
# cyl3 at z=cyl2_height (height cyl3_height)
# To union them properly:
assembly = cyl1.union(cyl2).union(cyl3)

# Step 7: Create the central cut-out, full length, centered
cutout = (
    cq.Workplane("XY")
    .circle(cutout_diameter/2)
    .extrude(cutout_height)
)

# Step 8: Subtract the cut-out from the assembly
result = assembly.cut(cutout)

# Export the result as STL
result.val().exportStl("Const.stl")