import cadquery as cq

# Dimensions
length = 1.23418
width = 0.617188
height = 0.75
cyl_dia = 0.380469
cyl_height = 0.140625
edge_padding = 0.118359

# Main body
lego = cq.Workplane("XY").box(length, width, height)

# Positions for bottom cylinders (measured from center of prism)
offset_x = (length / 2) - edge_padding - (cyl_dia / 2)
cyl_y = 0
cyl_z = -(height / 2) - (cyl_height / 2)

# First cylinder (near one end)
cyl1 = (
    cq.Workplane("XY")
    .center(-offset_x, cyl_y)
    .workplane(offset=cyl_z)
    .circle(cyl_dia / 2)
    .extrude(cyl_height)
)

# Second cylinder (near opposite end)
cyl2 = (
    cq.Workplane("XY")
    .center(offset_x, cyl_y)
    .workplane(offset=cyl_z)
    .circle(cyl_dia / 2)
    .extrude(cyl_height)
)

# Combine all parts
result = lego.union(cyl1).union(cyl2)

result.val().exportStl("MCTS_with_CoT.stl")