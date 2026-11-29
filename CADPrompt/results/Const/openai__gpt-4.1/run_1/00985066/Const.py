import cadquery as cq

# Step 1: Define dimensions (in meters)
upright_length = 0.05      # Depth of upright columns (X direction)
upright_width = 0.35      # Width of upright columns (Y direction)
horizontal_length = 1.175  # Length of tabletop (X direction)
horizontal_width = 0.35    # Width of tabletop (Y direction)
column_height = 0.725      # Height of upright columns (Z direction)
top_height = 0.025         # Thickness of tabletop (Z direction)

# For consistent placement, place origin at the center of the U-shaped table at the bottom
# X runs along the length (table width), Y runs along depth, Z is up

# Calculate positions
# Left upright position (left edge flush with table left edge)
left_upright_x = -(horizontal_length/2) + (upright_length/2)
left_upright_y = 0
left_upright_z = column_height / 2

# Right upright position (right edge flush with table right edge)
right_upright_x = (horizontal_length/2) - (upright_length/2)
right_upright_y = 0
right_upright_z = column_height / 2

# Tabletop position: center X, Y, Z is at top of uprights + half tabletop thickness
horizontal_section_x = 0
horizontal_section_y = 0
horizontal_section_z = column_height + (top_height/2)

# Step 2, 3, 4: Build the three parts
left_upright = (
    cq.Workplane("XY")
    .center(left_upright_x, left_upright_y)
    .rect(upright_length, upright_width)
    .extrude(column_height)
)

right_upright = (
    cq.Workplane("XY")
    .center(right_upright_x, right_upright_y)
    .rect(upright_length, upright_width)
    .extrude(column_height)
)

horizontal_section = (
    cq.Workplane("XY")
    .center(horizontal_section_x, horizontal_section_y)
    .rect(horizontal_length, horizontal_width)
    .extrude(top_height)
    .translate((0, 0, column_height))
)

# Step 9: Fuse the three solids
result = left_upright.union(right_upright).union(horizontal_section)

# Export
result.val().exportStl("Const.stl")