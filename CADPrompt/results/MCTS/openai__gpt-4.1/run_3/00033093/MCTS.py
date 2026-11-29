import cadquery as cq

# Plate dimensions
length = 1.16102
width = 0.0729
height = 1.5

# Hole parameters
dia = 0.072899
radius = dia/2

# Positions for holes
left_hole_from_left = 0.252909
right_hole_from_right = 0.127776
y_from_top = 0.595655

# Calculate centers for holes (origin at plate center)
x_left = -length/2 + left_hole_from_left
x_right = length/2 - right_hole_from_right
y_holes = width/2 - y_from_top

# 1. Create base plate
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# 2. Cut two holes from the top face
result = (
    result.faces("+Z")
    .workplane()
    .pushPoints([(x_left, y_holes), (x_right, y_holes)])
    .hole(dia, height)
)

# Export STL
result.val().exportStl("MCTS.stl")