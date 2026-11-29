import cadquery as cq
# The checker report claims missing cylinders, which suggests the cylinders were not properly combined or placed. Ensure cylinders are created below the prism and unioned correctly.
# Dimensions
length = 1.23418
width = 0.617188
height = 0.75
cyl_dia = 0.380469
cyl_height = 0.140625
padding = 0.118359
# Base prism (rectangular block)
base = cq.Workplane('XY').box(length, width, height, centered=(True, True, False))
# Compute positions for cylinders along the X axis (lengthwise)
cyl_x1 = -0.5 * length + padding + 0.5 * cyl_dia
cyl_x2 = 0.5 * length - padding - 0.5 * cyl_dia
cyl_y = 0  # centered along width
cyl_z = -cyl_height  # Place cylinders so they are flush with the bottom of the block
# Create two cylinders at the correct positions, then fuse them with the base
cylinders = (
    cq.Workplane('XY')
    .workplane(offset=cyl_z)
    .pushPoints([(cyl_x1, cyl_y), (cyl_x2, cyl_y)])
    .circle(cyl_dia / 2)
    .extrude(cyl_height)
)
# Union cylinders to base (cylinders are at the bottom)
result = base.union(cylinders)
result.val().exportStl("MCTS_with_Const.stl")
