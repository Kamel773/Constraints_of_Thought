import cadquery as cq
# The checker is correct: The rectangle and cylinder heights were swapped in the previous code. This is fixed below.
# Dimensions
rect_length = 0.333333
rect_width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222
cyl_height = 0.666667
# Create base rectangle
base = cq.Workplane('XY').rect(rect_length, rect_width).extrude(rect_height)
# Cylinder position: very close to one short edge, centered along width
cyl_x = -rect_length/2 + cyl_radius + 1e-6
cyl_y = 0
# Place cylinder on top of rectangle (protruding from top surface)
cylinder = (
    cq.Workplane('XY')
    .moveTo(cyl_x, cyl_y)
    .workplane(offset=rect_height)
    .circle(cyl_radius)
    .extrude(cyl_height)
)
# Combine
result = base.union(cylinder)
result.val().exportStl("MCTS_with_Const.stl")
