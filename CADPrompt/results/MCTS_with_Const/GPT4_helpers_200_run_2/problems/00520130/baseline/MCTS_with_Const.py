import cadquery as cq

# Main rectangle parameters
main_length = 1.05
main_width = 0.375
main_height = 0.9

# Groove rectangle parameters
groove_length = 0.6
groove_width = 0.15

groove_height = main_height  # extrude distance

# Create main body
result = cq.Workplane("XY").box(main_length, main_width, main_height)

# Compute the Y offsets so the groove rectangles are centered vertically on the sides
# Both grooves are placed on the left and right faces (X min and X max)

# Left face (X min)
left_face_x = -main_length/2

groove_y_offset = 0  # Centered vertically on the side (Y axis)
groove_z_offset = 0  # Centered vertically on the side (Z axis)

groove_origin_left = (left_face_x - groove_height/2, groove_y_offset, groove_z_offset)

# Add groove to left face (extrude outwards in -X direction)
result = result.faces("<X").workplane(centerOption="CenterOfBoundBox").center(0, 0).rect(groove_length, groove_width).extrude(-groove_height)

# Right face (X max)
right_face_x = main_length/2
groove_origin_right = (right_face_x + groove_height/2, groove_y_offset, groove_z_offset)

# Add groove to right face (extrude outwards in +X direction)
result = result.faces(">X").workplane(centerOption="CenterOfBoundBox").center(0, 0).rect(groove_length, groove_width).extrude(groove_height)

# Export STL
result.val().exportStl("MCTS_with_Const.stl")