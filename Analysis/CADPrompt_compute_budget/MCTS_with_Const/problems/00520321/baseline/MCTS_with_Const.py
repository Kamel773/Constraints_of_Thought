import cadquery as cq
# Dimensions
length = 1.23418
width = 0.617188
height = 0.75
cyl_dia = 0.380469
cyl_height = 0.140625
edge_pad = 0.118359
# Calculate cylinder positions (centered along width, offset along length with padding)
cyl_spacing = length - 2 * edge_pad
cyl_center_1_x = -0.5 * cyl_spacing / 2
cyl_center_2_x = 0.5 * cyl_spacing / 2
cyl_y = 0
cyl_z = -0.5 * height - 0.5 * cyl_height
# Start with base
result = cq.Workplane("XY").box(length, width, height)
# Add first cylinder under the block
result = result.union(
    cq.Workplane("XY")
    .center(-0.5 * (cyl_spacing - cyl_dia), 0)
    .workplane(offset=cyl_z)
    .circle(cyl_dia / 2)
    .extrude(cyl_height)
)
# Add second cylinder under the block
result = result.union(
    cq.Workplane("XY")
    .center(0.5 * (cyl_spacing - cyl_dia), 0)
    .workplane(offset=cyl_z)
    .circle(cyl_dia / 2)
    .extrude(cyl_height)
)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")