import cadquery as cq

# Plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Hole parameters
hole_diameter = 0.301003
hole_radius = hole_diameter / 2
num_holes = 3
first_hole_x = 0.446488
first_hole_y = 0.050167
hole_spacing = hole_diameter + 0.050167

# Create base plate
plate = cq.Workplane('XY').rect(length, width).extrude(height)

# Calculate hole centers
hole_centers = [
    (first_hole_x + i * hole_spacing, width / 2 - first_hole_y)
    for i in range(num_holes)
]

# Cut the three holes
for x, y in hole_centers:
    plate = plate.faces('>Z').workplane().pushPoints([(x - length / 2, y)]).hole(hole_diameter)

# Rotate 180 deg about Z for final orientation
result = plate.rotate((0, 0, 0), (0, 0, 1), 180)

result.val().exportStl("MCTS_with_CoT.stl")