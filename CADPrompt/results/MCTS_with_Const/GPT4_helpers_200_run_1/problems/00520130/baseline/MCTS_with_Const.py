import cadquery as cq
# Main rectangle parameters
main_length = 1.05
main_width = 0.375
main_height = 0.9
# Groove rectangle parameters
groove_length = 0.6
groove_width = 0.15
# Create main body
result = cq.Workplane('XY').box(main_length, main_width, main_height)
# Positions for groove rectangles (on left and right faces)
# The centers of the side faces in X are at +-(main_length/2)
# Place groove rectangles centered in Z and Y on each side face
face_z_center = 0
face_y_center = 0
z_offset = 0  # Centered in Z
# Left face
left_x = -main_length/2
result = result.union(
    cq.Workplane('XY')
      .transformed(offset=(left_x - groove_width/2, face_y_center, face_z_center))
      .box(groove_width, groove_length, main_height)
)
# Right face
right_x = main_length/2
result = result.union(
    cq.Workplane('XY')
      .transformed(offset=(right_x + groove_width/2, face_y_center, face_z_center))
      .box(groove_width, groove_length, main_height)
)
result.val().exportStl("MCTS_with_Const.stl")