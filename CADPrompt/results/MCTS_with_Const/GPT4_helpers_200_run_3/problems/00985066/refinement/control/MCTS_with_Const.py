import cadquery as cq

# This model matches the original request. The prior code defined the 2D U-profile including the horizontal section, then separately added another horizontal section on top. This caused a non-manifold shape (invalid solid). Here, each section is modeled as its own solid, then combined.

# Dimensions in meters
upright_length = 0.05        # Y (depth) of upright columns
upright_width = 0.35         # X (width) of upright columns
upright_height = 0.725       # Z (height) of upright columns
horiz_length = 1.175         # X (length) of horizontal section
horiz_width = 0.35           # Y (depth) of horizontal section
horiz_height = 0.025         # Z (height) of horizontal section

# The uprights must be wider (X) than the horizontal section
# Place horizontal section at the top, spanning between the uprights
# Place uprights at the ends, flush with the outside of the horizontal section

# Calculate upright X positions: left and right, flush with outside of horizontal
upright_x_offset = (horiz_length - upright_width) / 2
upright_z = (upright_height - horiz_height) / 2  # Center of upright
horiz_z = upright_height - horiz_height / 2      # Center of horizontal section (on top of uprights)

# Left upright
left_upright = (
    cq.Workplane("XY")
    .center(-upright_x_offset, 0)
    .box(upright_width, upright_length, upright_height - horiz_height, centered=(True, True, False))
)

# Right upright
right_upright = (
    cq.Workplane("XY")
    .center(upright_x_offset, 0)
    .box(upright_width, upright_length, upright_height - horiz_height, centered=(True, True, False))
)

# Horizontal section (sits on top of the uprights)
horizontal = (
    cq.Workplane("XY")
    .box(horiz_length, horiz_width, horiz_height, centered=(True, True, False))
    .translate((0, 0, upright_height - horiz_height))
)

# Union the three solids to form the upside-down table
result = left_upright.union(right_upright).union(horizontal)

result.val().exportStl("MCTS_with_Const.stl")
