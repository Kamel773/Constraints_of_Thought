import cadquery as cq
# Dimensions
rect_length = 0.333333
rect_width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222
cyl_height = 0.666667
# Create base rectangle
result = cq.Workplane('XY').box(rect_length, rect_width, rect_height)
# Calculate cylinder center position: place it near one long edge, centered along rectangle width
cyl_x = rect_length/2 - cyl_radius  # very close to +X face
cyl_y = 0  # center along width
cyl_z = rect_height/2  # base flush with top of rectangle
# Add protruding cylinder
result = result.union(
    cq.Workplane('XY')
    .center(cyl_x, cyl_y)
    .workplane(offset=cyl_z)
    .circle(cyl_radius)
    .extrude(cyl_height)
)
result.val().exportStl("MCTS_with_Const.stl")