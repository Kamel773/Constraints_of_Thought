import cadquery as cq
# Dimensions
main_length = 0.75
main_width = 0.28043
main_height = 0.02045
cut_length = 0.318403
cut_width = 0.157741
cut_offset_above_mid = 0.021963
# Create main prism (length along X, width along Y, height along Z)
result = cq.Workplane("XY").box(main_length, main_width, main_height)
# Cut-out is centered along X (length), offset in Y (width), starts at top (Z=+main_height/2)
cut_center_x = 0
cut_center_y = cut_offset_above_mid
# Cut the pocket through the whole thickness
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox") \
    .center(cut_center_x, cut_center_y) \
    .rect(cut_length, cut_width) \
    .cutBlind(-main_height)
# Rotate -90 deg about X axis (so original Z becomes Y, original Y becomes -Z)
result = result.rotate((0,0,0), (1,0,0), -90)
# After rotation, center the solid at the origin
# After rotation, dimensions are: X: main_length, Y: main_height, Z: main_width
result = result.translate((0, -main_height/2, -main_width/2))
result.val().exportStl("MCTS_with_Const.stl")
