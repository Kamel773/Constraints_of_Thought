import cadquery as cq

# Step 1: Define the dimensions for the columns and horizontal section
upright_length = 0.05  # meters (X direction)
upright_width = 0.35   # meters (Y direction)
horizontal_length = 1.175  # meters (distance between columns, X)
horizontal_width = 0.35    # meters (Y direction)

upright_height = 0.725    # meters (table leg height, Z)
horizontal_height = 0.025 # meters (tabletop thickness, Z)

# Step 2/3: Sketch the left and right upright columns as rectangles
# Origin at (0, 0); we place left column at x=0, right column at x=horizontal_length + upright_length
left_col_x = 0.0
right_col_x = horizontal_length + upright_length
col_y = 0.0

# Step 4: Sketch the horizontal section
# Centered between the columns, aligned at the bottom
# The tabletop (horizontal section) starts at x = upright_length/2 and ends at x = upright_length/2 + horizontal_length
horiz_x = upright_length / 2 + horizontal_length / 2
horiz_y = 0.0

# Step 5/6: Extrude the columns and horizontal section
# Create left upright column
left_col = (
    cq.Workplane("XY")
    .center(left_col_x + upright_length / 2, col_y)
    .rect(upright_length, upright_width)
    .extrude(upright_height)
)

# Create right upright column
right_col = (
    cq.Workplane("XY")
    .center(right_col_x - upright_length / 2, col_y)
    .rect(upright_length, upright_width)
    .extrude(upright_height)
)

# Create horizontal section (tabletop)
horiz_section = (
    cq.Workplane("XY")
    .center(horiz_x, horiz_y)
    .rect(horizontal_length, horizontal_width)
    .extrude(horizontal_height)
)

# Step 7: Position tabletop on top of legs
# The bottom of the horizontal section should be at the top of the columns
horiz_section = horiz_section.translate((0, 0, upright_height))

# Combine all parts
final_obj = left_col.union(right_col).union(horiz_section)

# Export as STL
final_obj.val().exportStl("Const.stl")