import cadquery as cq

# Dimensions
length = 1.5
width = 0.016304
height = 1.22283
hole_diameter = 0.130435
hole_spacing = 0.195652
first_hole_offset = 0.433378
num_holes = 3

# Create base solid
result = cq.Workplane('XY').box(length, width, height)

# Calculate hole positions
hole_centers = []
for i in range(num_holes):
    x = -length/2 + first_hole_offset + i*hole_spacing
    y = 0  # Centered in width
    z = 0  # Holes go through the width, so position doesn't matter for z
    hole_centers.append((x, y))

# Cut holes
result = (
    result.faces('>Y')
    .workplane(centerOption="CenterOfMass")
    .pushPoints(hole_centers)
    .hole(hole_diameter, width + 0.01)
)

result.val().exportStl("MCTS_with_Const.stl")