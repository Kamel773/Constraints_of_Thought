import cadquery as cq

# U-shaped sketch parameters
u_length = 0.75
u_width = 0.199115
u_thickness = 0.126106  # Let's use the same as the square's width as U arm thickness
extrude_height = 0.165929

# Square parameters
square_width = 0.126106
square_height = 0.225664

# Build U-shape (as a rectangle with a cutout)
u_base = (
    cq.Workplane("XY")
    .rect(u_length, u_width)
    .extrude(extrude_height)
)

# Cut out the inner area to make U-shape (open at the top)
# Let's define the cutout to leave 'arms' of thickness = u_thickness on left and right
cutout_length = u_length - 2 * u_thickness
cutout_width = u_width - u_thickness  # U opens at the top, leaves a bottom bar

u_shape = (
    u_base.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .center(0, u_thickness/2)
    .rect(cutout_length, cutout_width)
    .cutBlind(-extrude_height)
)

# Position squares at bottom left and right corners, slightly overlapping
# The bottom left corner of the U is at (-u_length/2, -u_width/2)
# Offset squares so they slightly overlap (say, by 15% of their width)
overlap = 0.15 * square_width

# Left square center position
left_x = -u_length/2 + square_width/2 - overlap
left_y = -u_width/2 + square_height/2 - overlap

# Right square center position
right_x = u_length/2 - square_width/2 + overlap
right_y = -u_width/2 + square_height/2 - overlap

# Create left square
left_square = (
    cq.Workplane("XY")
    .center(left_x, left_y)
    .rect(square_width, square_height)
    .extrude(extrude_height)
)

# Create right square
right_square = (
    cq.Workplane("XY")
    .center(right_x, right_y)
    .rect(square_width, square_height)
    .extrude(extrude_height)
)

# Combine all parts
result = u_shape.union(left_square).union(right_square)

# Export to STL
result.val().exportStl("CoT.stl")
