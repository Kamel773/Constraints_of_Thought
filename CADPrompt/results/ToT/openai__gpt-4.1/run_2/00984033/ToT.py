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

# First hole center position (from left, from top)
hole1_x = 0.446488
hole1_y = 0.050167

# Calculate Y position (from bottom, since CQ uses lower-left as origin)
hole1_y_from_bottom = height - hole1_y

# List of hole center positions (x, y)
hole_centers = [
    (hole1_x + i * hole_spacing, hole1_y_from_bottom) for i in range(num_holes)
]

# Build the plate
plate = (
    cq.Workplane("XY")
    .box(length, height, width, centered=(False, False, True))
    # The box is created from the lower-left corner at (0,0,0), width is thickness
    .faces("<Z").workplane(origin=(0,0,-width/2))  # Top face for hole placements
    .pushPoints([(x, y) for (x, y) in hole_centers])
    .hole(diameter)
    .rotate((0,0,0), (0,0,1), 180)
)

# Export as STL
plate.val().exportStl("ToT.stl")