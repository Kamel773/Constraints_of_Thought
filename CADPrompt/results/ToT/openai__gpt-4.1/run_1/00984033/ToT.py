import cadquery as cq

# Plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Hole parameters
diameter = 0.301003
radius = diameter / 2
num_holes = 3
hole_spacing = diameter + 0.050167

# First hole position (relative to top-left)
hole1_x = 0.446488
hole1_y = 0.050167

# Plate origin is at center, so adjust hole positions accordingly
plate_origin_x = -length / 2
plate_origin_y = -height / 2

# Calculate y-offset from center (top edge = +height/2)
hole_center_y = (height / 2) - hole1_y

# Build the plate
plate = cq.Workplane("XY").box(length, height, width, centered=(True, True, True))

# Add holes
for i in range(num_holes):
    hole_x = plate_origin_x + hole1_x + i * hole_spacing
    plate = plate.faces(">Z").workplane().pushPoints([
        (hole_x, hole_center_y)
    ]).hole(diameter)

# Rotate the part 180 degrees around Z axis
plate = plate.rotate((0, 0, 0), (0, 0, 1), 180)

# Export STL
plate.val().exportStl("ToT.stl")