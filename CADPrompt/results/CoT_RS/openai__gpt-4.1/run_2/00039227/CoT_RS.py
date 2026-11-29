import cadquery as cq

# 1. Create the main cylinder
cylinder_diameter = 1.27949
cylinder_height = 1  # Default height, can be changed
cyl = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)

# 2. Create the central rectangular cutout
gap_length = 0.787604
gap_width = 0.506095
# The rectangle is cut through the entire height
gap = (
    cq.Workplane("XY")
    .rect(gap_length, gap_width)
    .extrude(cylinder_height + 2)  # Extra to ensure complete cut
    .translate((0, 0, -1))  # Move down to ensure through cut
)

# 3. Subtract the rectangle from the cylinder
result = cyl.cut(gap)

# 4. Export as STL
result.val().exportStl("CoT_RS.stl")
