import cadquery as cq

# Parameters
u_length = 0.75
u_width = 0.199115
u_thickness = 0.165929
u_leg_width = 0.126106
u_opening_width = u_length - 2 * u_leg_width

square_w = 0.126106
square_h = 0.225664
extrude_height = u_thickness

def make_u_shape():
    # Draw the outer rectangle as a *wire*
    outer = cq.Workplane('XY').rect(u_length, u_width)
    # Draw the inner rectangle and position it
    inner = (
        cq.Workplane('XY')
        .center(0, 0)
        .rect(u_opening_width, u_width - u_leg_width)
        .translate(((0), (-u_leg_width/2)))  # move down so legs are at bottom-up
    )
    # Both outer and inner need to be wires. Use .cut() requires solids, so let's use .cut() after extruding OR do 2D wire difference.
    # Easiest: Use .rect(...).rect(..., forBoth=True).extrude() for U-shape:
    u_wp = (
        cq.Workplane('XY')
        .rect(u_length, u_width)
        .rect(u_opening_width, u_width - u_leg_width)
    )
    return u_wp

# Create U-shaped base (profile, extrude after union)
u_shape = make_u_shape().extrude(extrude_height)

# Calculate square positions so they overlap bottom corners of U
x_overlap = 0.1 * square_w
y_overlap = 0.1 * square_h

# Left square center
left_sq_x = -u_length/2 + square_w/2 - x_overlap
left_sq_y = -u_width/2 + square_h/2 - y_overlap
# Right square center
right_sq_x = u_length/2 - square_w/2 + x_overlap
right_sq_y = -u_width/2 + square_h/2 - y_overlap

# Create left square and extrude
left_square = (
    cq.Workplane('XY')
    .center(left_sq_x, left_sq_y)
    .rect(square_w, square_h)
    .extrude(extrude_height)
)

# Create right square and extrude
right_square = (
    cq.Workplane('XY')
    .center(right_sq_x, right_sq_y)
    .rect(square_w, square_h)
    .extrude(extrude_height)
)

# Combine all parts
result = u_shape.union(left_square).union(right_square)

# Export STL
result.val().exportStl("CoT.stl")
