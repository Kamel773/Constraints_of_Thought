import cadquery as cq

# Base U-shaped rectangle parameters
u_length = 0.75
u_width = 0.199115
u_height = 0.165929

# Square parameters
sq_w = 0.126106
sq_h = 0.225664

# The U shape is a rectangle with a rectangular notch removed from the top (open upwards). Let's define the U as a rectangle, minus a smaller rectangle at the top middle.

# Define U wall thickness as the width of the 'legs' (make it the same as the width, so the open gap is full width minus twice the wall thickness)
leg_thickness = (u_width / 2) * 0.7
# Open gap width: u_length - 2*leg_thickness
open_gap_width = u_length - 2*leg_thickness
u_leg_height = u_width
u_bottom_height = leg_thickness

# Start base U shape
u = (
    cq.Workplane("XY")
    .rect(u_length, u_width)
    .rect(open_gap_width, u_width - leg_thickness)
    .extrude(u_height)
)

# Positioning for the squares
# The U spans from x=-(u_length/2) to +(u_length/2), y=-(u_width/2) to +(u_width/2)
# The bottom left corner of U is at (-(u_length/2), -(u_width/2))
# Place the left square so it slightly overlaps with this corner.
# Let's offset the left square slightly (-0.01 units) in both x and y to ensure overlap.
offset = 0.01
left_sq_x = -(u_length/2) - (sq_w/2) + offset
left_sq_y = -(u_width/2) - (sq_h/2) + offset

right_sq_x = (u_length/2) + (sq_w/2) - offset
right_sq_y = -(u_width/2) - (sq_h/2) + offset

# Add left square
u = (
    u.union(
        cq.Workplane("XY")
        .center(left_sq_x, left_sq_y)
        .rect(sq_w, sq_h)
        .extrude(u_height)
    )
)

# Add right square
u = (
    u.union(
        cq.Workplane("XY")
        .center(right_sq_x, right_sq_y)
        .rect(sq_w, sq_h)
        .extrude(u_height)
    )
)

u.val().exportStl("MCTS_with_CoT.stl")