import cadquery as cq

# Parameters
square_length = 1.1056     # X-direction
square_width = 1.22951     # Y-direction

rect_ext_length = 1.76342  # Extension rectangle along X (sticks out from edge)
rect_ext_width = 0.368852  # Extension rectangle along Y (vertical thickness)
rect_ext_height = 2 * rect_ext_width  # Rectangle height in Z (not used here)

extrude_depth = 0.122951   # Final extrusion in Z

# Calculate positions (centered at origin)
half_sq_len = square_length / 2
half_sq_wid = square_width / 2
half_rect_wid = rect_ext_width / 2
half_rect_len = rect_ext_length / 2

# Step 1: Create main square (rectangle) in XY plane, centered at origin, and immediately make a solid (extrude)
main_square = (
    cq.Workplane('XY')
    .rect(square_length, square_width)
    .extrude(extrude_depth)
)

# Step 2: Create left extension rectangle, extruded
left_rect_center_x = -half_sq_len - half_rect_len
left_rect_center_y = 0  # Centered vertically
left_extension = (
    cq.Workplane('XY')
    .center(left_rect_center_x, left_rect_center_y)
    .rect(rect_ext_length, rect_ext_width)
    .extrude(extrude_depth)
)

# Step 3: Create right extension rectangle, extruded
right_rect_center_x = half_sq_len + half_rect_len
right_rect_center_y = 0
right_extension = (
    cq.Workplane('XY')
    .center(right_rect_center_x, right_rect_center_y)
    .rect(rect_ext_length, rect_ext_width)
    .extrude(extrude_depth)
)

# Step 4: Combine all solids
result = main_square.union(left_extension).union(right_extension)

# Export as STL
result.val().exportStl("Const.stl")