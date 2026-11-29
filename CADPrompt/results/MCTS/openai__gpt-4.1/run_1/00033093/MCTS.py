import cadquery as cq

# Plate dimensions
length = 1.16102
width = 0.0729
height = 1.5

# Hole parameters
diam = 0.072899
radius = diam / 2.0

# Hole positions (from edges)
left_hole_x_from_left = 0.252909
right_hole_x_from_right = 0.127776
y_from_top = 0.595655

# Calculate X positions (rectangle is centered at origin)
x_left = -length/2 + left_hole_x_from_left
x_right = length/2 - right_hole_x_from_right
# Calculate Y position (from top edge)
y_top = width/2 - y_from_top

# 1. Sketch and extrude the plate
plate = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# 2. Cut the two holes from the top face
holes = [
    (x_left, y_top),
    (x_right, y_top)
]

result = (
    plate
    .faces("+Z")
    .workplane()
    .pushPoints(holes)
    .hole(diam)
)

# Export as STL
result.val().exportStl("MCTS.stl")