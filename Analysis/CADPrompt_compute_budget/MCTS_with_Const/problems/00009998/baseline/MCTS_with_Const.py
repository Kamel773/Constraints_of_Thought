import cadquery as cq
# Dimensions
length = 0.333333
width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222
cyl_height = 0.666667
# Create the base rectangle
result = cq.Workplane('XY').box(length, width, rect_height)
# Position for the cylinder: Centered along one short (width) edge, flush with the base, protruding from top
# The center of the cylinder should be at x = -length/2 (left edge), y = 0 (center on width), z = rect_height/2 (top face)
result = result.union(
    cq.Workplane('XY')
    .center(-length/2, 0)
    .workplane(offset=rect_height/2)
    .circle(cyl_radius)
    .extrude(cyl_height)
)
result.val().exportStl("MCTS_with_Const.stl")