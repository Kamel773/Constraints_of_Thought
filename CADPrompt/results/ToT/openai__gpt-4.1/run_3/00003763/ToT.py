import cadquery as cq

# Dimensions
cyl1_height = 0.248985
cyl1_diameter = 0.192096
cyl2_height = 0.220645
cyl2_diameter = 0.13302
cyl3_height = 0.070261
cyl3_diameter = 0.250707
cutout_height = cyl1_height + cyl2_height + cyl3_height  # 0.539891
cutout_diameter = 0.098666

# Create first cylinder
cyl1 = cq.Workplane("XY").circle(cyl1_diameter/2).extrude(cyl1_height)

# Add second cylinder on top of the first
cyl2 = (
    cq.Workplane("XY")
    .circle(cyl2_diameter/2)
    .extrude(cyl2_height)
    .translate((0, 0, cyl1_height))
)

# Add third cylinder on top of the second
cyl3 = (
    cq.Workplane("XY")
    .circle(cyl3_diameter/2)
    .extrude(cyl3_height)
    .translate((0, 0, cyl1_height + cyl2_height))
)

# Combine all cylinders
assembly = cyl1.union(cyl2).union(cyl3)

# Create cutout (centered through entire assembly)
cutout = (
    cq.Workplane("XY")
    .circle(cutout_diameter/2)
    .extrude(cutout_height)
)

final = assembly.cut(cutout)

# Export as STL
final.val().exportStl("ToT.stl")