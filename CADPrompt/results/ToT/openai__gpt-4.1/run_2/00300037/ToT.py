import cadquery as cq

# Dimensions
u_length = 0.75
u_width = 0.199115
u_thickness = 0.165929
square_w = 0.126106
square_h = 0.225664

# U-shaped sketch parameters
leg_width = 0.126106  # Set leg width equal to square width for overlap
leg_length = u_length
bottom_bar_height = u_width

# U-shape profile points (start at bottom left)
u_profile = [
    (0, 0),
    (0, bottom_bar_height),
    (leg_width, bottom_bar_height),
    (leg_width, bottom_bar_height - leg_width),
    (u_length - leg_width, bottom_bar_height - leg_width),
    (u_length - leg_width, bottom_bar_height),
    (u_length, bottom_bar_height),
    (u_length, 0),
    (u_length - leg_width, 0),
    (u_length - leg_width, bottom_bar_height - leg_width),
    (leg_width, bottom_bar_height - leg_width),
    (leg_width, 0),
    (0, 0)
]

# Create U-shape
result = (
    cq.Workplane("XY")
    .polyline(u_profile)
    .close()
    .extrude(u_thickness)
)

# Position squares so they slightly overlap the U's bottom corners
left_square_x = -square_w * 0.15  # negative so it slightly overlaps
left_square_y = -square_h * 0.15
right_square_x = u_length - square_w * 0.85  # slightly overlaps
right_square_y = -square_h * 0.15

# Left square
left_square = (
    cq.Workplane("XY")
    .moveTo(left_square_x + square_w/2, left_square_y + square_h/2)
    .rect(square_w, square_h)
    .extrude(u_thickness)
)

# Right square
right_square = (
    cq.Workplane("XY")
    .moveTo(right_square_x + square_w/2, right_square_y + square_h/2)
    .rect(square_w, square_h)
    .extrude(u_thickness)
)

# Combine all
final = result.union(left_square).union(right_square)

# Export STL
final.val().exportStl("ToT.stl")