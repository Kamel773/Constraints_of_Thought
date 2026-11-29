import cadquery as cq
# Dimensions
main_length = 0.75
main_width = 0.28043
main_height = 0.02045
cut_length = 0.318403
cut_width = 0.157741
cut_offset_above_mid = 0.021963
# Create main prism
result = cq.Workplane("XY").box(main_length, main_width, main_height)
# Calculate center position for cut-out (on top face, Z = +main_height/2)
cut_center_x = 0
cut_center_y = cut_offset_above_mid
cut_center_z = main_height / 2 - (main_height / 2)  # Pocket starts at top face
# Cut the pocket
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox")\
    .center(cut_center_x, cut_center_y)\
    .rect(cut_length, cut_width)\
    .cutBlind(-main_height)
# Rotate -90 deg about X axis
result = result.rotate((0,0,0), (1,0,0), -90)
# Center in 3D space (move so its centroid is at the origin)
result = result.translate((0, 0, -main_height/2))
result.val().exportStl("MCTS_with_Const.stl")