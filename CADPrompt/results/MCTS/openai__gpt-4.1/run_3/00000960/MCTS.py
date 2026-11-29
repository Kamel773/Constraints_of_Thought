import cadquery as cq

# Base rectangle parameters
base_length = 0.75       # X direction
base_width = 0.75        # Y direction
base_height = 0.00195    # Z direction

# Second rectangle parameters
sec_length = 0.281257    # X direction
sec_width = 0.0625       # Y direction

# Origin is at (0,0,0). Build base rectangle on XY plane, centered at origin.
# Step 1: Create base rectangle
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Step 2: Position and create the second rectangle
# The left edge of the second rectangle aligns with the right edge of the base
# The bottom edge of the second rectangle starts halfway up the base rectangle's width
#
# Base's right edge X = +0.75/2 = +0.375
# Second rectangle's left edge X = +0.375
# So center of second rectangle in X: 0.375 + sec_length/2
#
# For Y:
# Base rectangle extends from -0.375 to +0.375
# Halfway up the height: bottom Y = -0.375 + 0.75/2 = 0.0
# So bottom edge Y = 0.0, so center in Y = 0.0 + sec_width/2
#
# Place on top of the base (start at Z=0)
sec_center_x = 0.375 + sec_length/2
sec_center_y = 0.0 + sec_width/2

second_rect = (
    cq.Workplane("XY")
    .center(sec_center_x, sec_center_y)
    .rect(sec_length, sec_width)
    .extrude(base_height)
)

# Combine both solids
result = base.union(second_rect)

# Export as STL
result.val().exportStl("MCTS.stl")