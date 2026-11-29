import cadquery as cq

# Parameters
dim_length = 0.668421  # X-direction (length)
dim_width = 0.334211   # Y-direction (width)
dim_height = 0.668421  # Z-direction (extrusion)
circle_diameter = 0.2625
circle_radius = circle_diameter / 2

# Create the base square block
block = cq.Workplane("XY").box(dim_length, dim_width, dim_height, centered=(True, True, False))

# The top face is at Z = 0 (since box is not centered in Z), so the sketch should be on the top face
# Calculate the position of the circle center: the corner is at (dim_length/2, dim_width/2)
circle_center_x = dim_length / 2
circle_center_y = dim_width / 2

# Create the cutout sketch on the top face
cutout = (
    cq.Workplane("XY")
    .moveTo(circle_center_x, circle_center_y)
    .circle(circle_radius)
    .extrude(-dim_height)  # Cut downwards through the block
)

# Subtract the cutout from the block
result = block.cut(cutout)

# Export as STL
result.val().exportStl("CoT_RS.stl")
