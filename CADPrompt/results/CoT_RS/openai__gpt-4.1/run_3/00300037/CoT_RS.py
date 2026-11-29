import cadquery as cq

# Parameters
u_length = 0.75
u_width = 0.199115
u_thickness = 0.165929
square_w = 0.126106
square_h = 0.225664

# U-shape parameters
leg_width = (u_width - 0.1 * u_width) / 2  # Make inner gap 0.8x width of U, legs 0.1x width each
leg_width = min(leg_width, 0.04)  # Clamp leg width to avoid negative values
inner_gap = u_width - 2 * leg_width

# Start base U-shape
result = (
    cq.Workplane("XY")
    # Draw U-shape as a rectangle with a subtracted rectangle (the cutout)
    .rect(u_length, u_width)
    .extrude(u_thickness)
    .faces("<Z")
    .workplane()
    # Cut out the inner gap to form U (open at the top, so cut from top edge)
    .rect(u_length - 2*leg_width, inner_gap)
    .cutBlind(-u_thickness)
)

# Position for left square (bottom left corner, slight overlap)
square_left_x = -u_length/2 + square_w/2 - 0.01   # Overlap by 0.01 units
square_left_y = -u_width/2 + square_h/2 - 0.01

# Position for right square (bottom right corner, slight overlap)
square_right_x = u_length/2 - square_w/2 + 0.01   # Overlap by 0.01 units
square_right_y = -u_width/2 + square_h/2 - 0.01

# Add left square
result = (
    result
    .faces("<Z")
    .workplane()
    .center(square_left_x, square_left_y)
    .rect(square_w, square_h)
    .extrude(u_thickness)
)

# Add right square
result = (
    result
    .faces("<Z")
    .workplane()
    .center(square_right_x, square_right_y)
    .rect(square_w, square_h)
    .extrude(u_thickness)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")