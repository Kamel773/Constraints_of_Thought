import cadquery as cq

# Dimensions
length = 1.5
width = 0.016304
height = 1.22283
hole_diameter = 0.130435
hole_spacing = 0.195652
first_hole_y = 0.433378
num_holes = 3

# Create the base box
result = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# Center of the box in Y (width) direction
center_y = 0
# Since box is centered in X, left edge X = -length/2
left_edge_x = -length / 2

# Place the holes
for i in range(num_holes):
    hole_x = left_edge_x + first_hole_y + i * hole_spacing
    result = result.faces(">Z").workplane(origin=(hole_x, center_y)).hole(hole_diameter)

result.val().exportStl("MCTS_with_CoT.stl")