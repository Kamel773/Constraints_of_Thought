import cadquery as cq

# Plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Hole parameters
hole_diameter = 0.301003
hole_radius = hole_diameter / 2
num_holes = 3
spacing = hole_diameter + 0.050167

# First hole position relative to the plate's origin (centered at (0,0,0))
# The top face is at z = +height/2, left edge at x = -length/2
dist_left = 0.446488
dist_top = 0.050167
first_hole_x = -length/2 + dist_left
first_hole_z = height/2 - dist_top
hole_y = 0  # centered in width (plate is thin)

# Calculate all hole centers (aligned along X)
hole_centers = [
    (first_hole_x + i * spacing, hole_y, first_hole_z)
    for i in range(num_holes)
]

# Create the plate
result = cq.Workplane("XY").box(length, width, height)

# Cut all holes as through holes using the center positions
for x, y, z in hole_centers:
    # Move to the hole center on the top face
    result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").transformed(offset=(x, 0, 0)).hole(hole_diameter, height)

# Rotate 180 degrees around Z axis
result = result.rotate((0,0,0), (0,0,1), 180)

result.val().exportStl("MCTS_with_Const.stl")
