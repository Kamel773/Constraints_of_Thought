import cadquery as cq

# Parameters
u_length = 0.75
u_width = 0.199115
u_thickness = 0.165929
square_w = 0.126106
square_h = 0.225664

# U-shape: make a rectangle, then cut out the center to form a U
leg_thickness = (u_width - square_h) / 2  # thickness of U 'legs'
bridge_height = leg_thickness             # thickness of U 'bridge' (bottom bar)

# Start with a full rectangle
u = (
    cq.Workplane("XY")
    .rect(u_length, u_width)
    .extrude(u_thickness)
)

# Cut out the inside of the U to make it a U shape
u = (
    u.faces("<Z")
    .workplane()
    .center(0, bridge_height)
    .rect(u_length - 2*leg_thickness, u_width - bridge_height)
    .cutThruAll()
)

# Square positions:
# Left square: bottom left corner, slightly overlapping
left_x = -u_length/2 + square_w/2 - 0.01  # -0.01 for slight overlap
left_y = -u_width/2 + square_h/2 - 0.01

# Right square: bottom right corner, slightly overlapping
right_x = u_length/2 - square_w/2 + 0.01  # +0.01 for slight overlap
right_y = -u_width/2 + square_h/2 - 0.01

# Add left square
u = (
    u.faces("<Z")
    .workplane()
    .center(left_x, left_y)
    .rect(square_w, square_h)
    .extrude(u_thickness)
)

# Add right square
u = (
    u.faces("<Z")
    .workplane()
    .center(right_x, right_y)
    .rect(square_w, square_h)
    .extrude(u_thickness)
)

# Export to STL
u.val().exportStl("ToT.stl")