import cadquery as cq

# U-shape parameters
outer_length = 0.75
outer_width = 0.199115
thickness = 0.165929

# U profile leg thickness (to create a U, need to subtract central rectangle)
# Let's set the U wall thickness as 0.065 units (arbitrary, as not specified)
u_wall = 0.065
# Ensure the U opening is on the top (positive Y)

# Square parameters
square_width = 0.126106
square_height = 0.225664

# Build the base U outer rectangle
result = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .extrude(thickness)
)
# Cut the inner rectangle to form the U profile (open at top edge)
# The inner rectangle is inset by u_wall from left, right, and bottom
inner_length = outer_length - 2 * u_wall
inner_width = outer_width - u_wall  # open at top, so not subtracting from top

# Position the inner rectangle so it leaves the bottom and side walls, but open at the top
# The bottom left corner of the outer rectangle is at (-outer_length/2, -outer_width/2)
# So, the inner rectangle should be positioned at (0, -outer_width/2 + u_wall/2)

result = (
    result.faces('>Z')
    .workplane(invert=True)
    .center(0, -outer_width/2 + u_wall/2)
    .rect(inner_length, inner_width, centered=[True, False])
    .cutBlind(-thickness)
)

# Position for bottom left square
# Bottom left corner of U is at (-outer_length/2, -outer_width/2)
# Place the square so that it slightly overlaps (by e.g., 0.02 units) with U's corner
left_offset_x = -outer_length/2 - square_width/2 + 0.02
left_offset_y = -outer_width/2 - square_height/2 + 0.02

# Position for bottom right square
right_offset_x = outer_length/2 + square_width/2 - 0.02
right_offset_y = left_offset_y  # symmetric along X

# Add the left square
result = (
    result.union(
        cq.Workplane("XY")
        .center(left_offset_x, left_offset_y)
        .rect(square_width, square_height)
        .extrude(thickness)
    )
)
# Add the right square
result = (
    result.union(
        cq.Workplane("XY")
        .center(right_offset_x, right_offset_y)
        .rect(square_width, square_height)
        .extrude(thickness)
    )
)

# Export as STL
result.val().exportStl("MCTS.stl")