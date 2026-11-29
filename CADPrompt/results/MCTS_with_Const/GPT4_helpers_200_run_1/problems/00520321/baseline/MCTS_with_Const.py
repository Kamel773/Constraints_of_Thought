import cadquery as cq
# Dimensions
length = 1.23418
width = 0.617188
height = 0.75
cyl_d = 0.380469
cyl_h = 0.140625
pad = 0.118359
# Prism base
result = cq.Workplane('XY').box(length, width, height, centered=(True, True, False))
# Cylinder positions (centered along width, symmetrically along length)
cyl_y = 0
cyl_z = 0  # bottom face
cyl_x1 = -((length/2) - pad - (cyl_d/2))
cyl_x2 = ((length/2) - pad - (cyl_d/2))
# Add first cylinder
result = result.union(
    cq.Workplane('XY')
    .center(cyl_x1, cyl_y)
    .circle(cyl_d/2)
    .extrude(cyl_h)
)
# Add second cylinder
result = result.union(
    cq.Workplane('XY')
    .center(cyl_x2, cyl_y)
    .circle(cyl_d/2)
    .extrude(cyl_h)
)
result.val().exportStl("MCTS_with_Const.stl")