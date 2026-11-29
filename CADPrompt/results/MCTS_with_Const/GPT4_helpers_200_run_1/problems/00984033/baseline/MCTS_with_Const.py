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
first_hole_y = height / 2 - 0.050167  # Top edge is at height/2 in CQ box origin
spacing = hole_diameter + 0.050167

# Start with plate centered on origin (default CQ box)
result = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Generate hole centers
hole_centers = [
    (first_hole_x + i * spacing - length / 2, width / 2, height / 2 - 0.050167)
    for i in range(num_holes)
]

# Cut holes
for x, y, z in hole_centers:
    result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").transformed(offset=(x, 0, 0)).hole(hole_diameter, height)

# Rotate 180 degrees around Z axis
result = result.rotate((0,0,0), (0,0,1), 180)

result.val().exportStl("MCTS_with_Const.stl")