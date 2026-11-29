import cadquery as cq

# Step 1: Define the widths for the 'U' shape's vertical columns and horizontal section
table_column_width = 0.416667
horizontal_section_width = 0.2083335  # 0.416667 / 2
assert table_column_width == 2 * horizontal_section_width

# Step 2: Set the outer dimensions of the 'U'
U_outer_width = 1.0  # Must be > 2 * column_width
U_outer_height = 0.7  # Must be > column_width

# Step 3 & 4: Sketch the left and right vertical columns as rectangles and extrude them
left_col = (
    cq.Workplane("XY")
    .rect(table_column_width, U_outer_height)
    .extrude(horizontal_section_width)
    .translate((table_column_width / 2, U_outer_height / 2, 0))
)
right_col_x = U_outer_width - table_column_width / 2
right_col = (
    cq.Workplane("XY")
    .rect(table_column_width, U_outer_height)
    .extrude(horizontal_section_width)
    .translate((right_col_x, U_outer_height / 2, 0))
)

# Step 5: Sketch the bottom horizontal section as a rectangle and extrude it
bottom_rect = (
    cq.Workplane("XY")
    .rect(U_outer_width, horizontal_section_width)
    .extrude(horizontal_section_width)
    .translate((U_outer_width / 2, horizontal_section_width / 2, 0))
)

# Step 6: Combine the three solids into a single 'U'-shaped profile
U_profile = left_col.union(right_col).union(bottom_rect)

# Step 8: Locate the center of the upper horizontal surface for the hole
hole_diameter = 0.1375
hole_center_x = U_outer_width / 2
hole_center_y = U_outer_height - horizontal_section_width / 2

# Step 9 & 10: Create and cut a circular hole on the top face
# The top of the 'U' is at z = horizontal_section_width
# Ensure to select only the top planar face of the bottom horizontal section for the hole
# Get the top face of the bottom_rect (horizontal part)
top_face = U_profile.faces(cq.selectors.BoxSelector((0,0,horizontal_section_width-1e-6),(U_outer_width, U_outer_height, horizontal_section_width+1e-6))).faces("+Z")

# Workplane on that coplanar face
result = (
    top_face
    .workplane(centerOption="CenterOfMass")
    .center(hole_center_x - U_outer_width/2, hole_center_y - horizontal_section_width/2)
    .hole(hole_diameter)
)

# Export the result
result.val().exportStl("Const.stl")