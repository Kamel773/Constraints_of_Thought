import cadquery as cq

# Parameters
u_length = 0.75           # Outer rectangle length (X direction)
u_width = 0.199115        # Outer rectangle width (Y direction)
u_thickness = 0.059      # U wall thickness (chosen to leave open bottom)
u_extrude = 0.165929     # Extrusion height

square_w = 0.126106       # Square width (X direction)
square_h = 0.225664       # Square height (Y direction)

# 1. Create U-shaped profile
# We'll create the outer rectangle then cut an inner rectangle to form the U shape.
# We'll make the U open on the bottom (along Y axis)

leg_thick = 0.059
inner_length = u_length - 2*leg_thick
inner_width = u_width - leg_thick  # U is open at the bottom, so cut deeper in Y

# The inner cutout is shifted upward so it leaves two legs at the sides
# We'll shift it in Y by -leg_thick/2 so that the bottom of the inner cutout is flush with the outer rectangle's bottom

# Create the 2D profile and extrude to make solid U shape
u_shape = (
    cq.Workplane("XY")
    .rect(u_length, u_width)
    .extrude(u_extrude)
    .faces("<Z").workplane(centerOption="CenterOfMass")
    .transformed(offset=(0, leg_thick/2, 0))
    .rect(inner_length, inner_width)
    .cutBlind(-u_extrude)
)

# 2. Squares at bottom left and right corners (slightly overlapping)
# Bottom left corner: min X, min Y
# Bottom right corner: max X, min Y

# Calculate the bottom left outer corner position
x_left = -u_length/2
x_right = u_length/2
y_bottom = -u_width/2

# To slightly overlap, let's shift each square so that a part of it is inside the U body
# We'll shift the square so that about 1/4 of its width and height overlaps
x_overlap = square_w * 0.25
# y_overlap: Since the square is taller than the U body, we'll ensure it extends up from the bottom
# We'll align the bottom of the square with the U base, so overlapping in Y is natural

# Left square position (center):
x_sq_left = x_left + square_w/2 - x_overlap
# Right square position (center):
x_sq_right = x_right - square_w/2 + x_overlap

y_sq = y_bottom - square_h/2 + square_h*0.25  # Make sure it overlaps up into the U shape

# Left square
left_square = (
    cq.Workplane("XY")
    .center(x_sq_left, y_sq)
    .rect(square_w, square_h)
    .extrude(u_extrude)
)

# Right square
right_square = (
    cq.Workplane("XY")
    .center(x_sq_right, y_sq)
    .rect(square_w, square_h)
    .extrude(u_extrude)
)

# Combine all parts
final = u_shape.union(left_square).union(right_square)

# Export to STL
final.val().exportStl("MCTS.stl")