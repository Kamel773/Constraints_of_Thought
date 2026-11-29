import cadquery as cq

# Parameters
rect_length = 0.333333
rect_width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222
cyl_height = 0.666667

# Start by creating the base rectangle and extruding
result = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Place the cylinder near one of the short (width) edges, centered in width, very close to the edge
# Let's assume we place it exactly at one short edge, but not protruding off the rectangle
# The center of the top face is (0, 0, rect_height)
# Along X, to be near one short edge: x = -(rect_length/2) + cyl_radius
# Along Y, centered: y = 0
cyl_center_x = -(rect_length / 2) + cyl_radius
cyl_center_y = 0
cyl_center_z = rect_height  # On top of the base

result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(cyl_center_x, cyl_center_y)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Export to STL
result.val().exportStl("MCTS.stl")