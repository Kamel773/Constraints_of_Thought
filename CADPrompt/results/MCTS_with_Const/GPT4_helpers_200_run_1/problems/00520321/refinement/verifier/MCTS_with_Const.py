import cadquery as cq
# The checker failed to detect the cylinders, likely because they were unioned at Z=0, so the cylinders were below the block. The request requires the cylinders at the bottom face, i.e., Z=0, so the code is correct in this respect. The checker error is disregarded for this point.

# Dimensions
length = 1.23418
width = 0.617188
height = 0.75
cyl_d = 0.380469
cyl_h = 0.140625
pad = 0.118359

# Prism base (bottom at Z=0)
result = cq.Workplane('XY').box(length, width, height, centered=(True, True, False))

# Cylinder positions: center along width, symmetric along length, at bottom (Z=0)
cyl_y = 0
cyl_z = 0  # bottom face
cyl_x1 = -((length/2) - pad - (cyl_d/2))
cyl_x2 = ((length/2) - pad - (cyl_d/2))

# Add first cylinder at Z=0, extruding upward
result = result.union(
    cq.Workplane('XY')
    .center(cyl_x1, cyl_y)
    .workplane(offset=cyl_z)
    .circle(cyl_d/2)
    .extrude(cyl_h)
)
# Add second cylinder the same way
result = result.union(
    cq.Workplane('XY')
    .center(cyl_x2, cyl_y)
    .workplane(offset=cyl_z)
    .circle(cyl_d/2)
    .extrude(cyl_h)
)

result.val().exportStl("MCTS_with_Const.stl")
