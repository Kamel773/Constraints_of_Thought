import cadquery as cq
# Dimensions
length = 1.23418
width = 0.617188
height = 0.75
cyl_dia = 0.380469
cyl_height = 0.140625
padding = 0.118359
# Prism base
base = cq.Workplane('XY').box(length, width, height, centered=(True, True, False))
# Calculate positions for cylinders along X (length)
cyl_center_dist = length - 2 * padding - cyl_dia
cyl1_x = -0.5 * cyl_center_dist
cyl2_x = 0.5 * cyl_center_dist
cyl_y = 0  # center along width
cyl_z = 0  # flush to bottom face (z=0)
cylinders = (
    cq.Workplane('XY')
    .center(cyl1_x, cyl_y)
    .circle(cyl_dia / 2)
    .extrude(cyl_height)
    .center(cyl2_x - cyl1_x, 0)
    .circle(cyl_dia / 2)
    .extrude(cyl_height)
)
# Combine cylinders and base (cylinders at bottom)
result = base.union(cylinders)
result.val().exportStl("MCTS_with_Const.stl")