import cadquery as cq

u_length = 0.75
u_width = 0.199115
u_thickness = 0.165929
square_x = 0.126106
square_y = 0.225664
overlap = 0.01
leg_width = 0.125  # Arbitrary U leg width (user to adjust if needed)

# Make the U outer profile (as wire, then makeSolid)
wp = cq.Workplane('XY')
# Build the U-section as a 2D sketch, then extrude directly

# U shape: Outer rectangle, then remove middle (open side down, like letter U)
u_profile = (
    wp.rect(u_length, u_width)
      .rect(u_length - 2*leg_width, u_width - leg_width, forConstruction=True)
      .vertices((1,-1)) # Lower corners only, but just to reset context
      .workplane(offset=0)
)
# Instead of above, for classic 'U', make a closed wire by composing rectangles & lines, but here do as:
u_profile = (
    cq.Workplane("XY")
    .moveTo(-u_length/2, -u_width/2)  # Start at lower-left
    .lineTo(-u_length/2, u_width/2)   # Up left side
    .lineTo(-u_length/2 + leg_width, u_width/2)
    .lineTo(-u_length/2 + leg_width, -u_width/2 + leg_width)
    .lineTo(u_length/2 - leg_width, -u_width/2 + leg_width)
    .lineTo(u_length/2 - leg_width, u_width/2)
    .lineTo(u_length/2, u_width/2)
    .lineTo(u_length/2, -u_width/2)
    .close()
)

u_body = u_profile.extrude(u_thickness)

# Place the square tabs
left_x = -u_length / 2 + square_x / 2 - overlap
left_y = -u_width / 2 + square_y / 2 - overlap
right_x = u_length / 2 - square_x / 2 + overlap
right_y = -u_width / 2 + square_y / 2 - overlap

left_square = cq.Workplane('XY').center(left_x, left_y).rect(square_x, square_y).extrude(u_thickness)
right_square = cq.Workplane('XY').center(right_x, right_y).rect(square_x, square_y).extrude(u_thickness)

# Union the body and the tabs
result = u_body.union(left_square).union(right_square)

result.val().exportStl('CoV.stl')