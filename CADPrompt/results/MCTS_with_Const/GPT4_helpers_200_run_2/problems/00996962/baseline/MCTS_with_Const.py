import cadquery as cq
length = 1.5
width = 1.37143
thickness = 0.078171
groove_length = 0.085714
groove_height = thickness
groove_left_offset = 0.685714
# Base plate
result = cq.Workplane("XY").rect(length, width).extrude(thickness)
# Groove position: starts 0.685714 from left edge, so center of groove is at (groove_left_offset + groove_length/2 - length/2, front face)
groove_center_x = -length/2 + groove_left_offset + groove_length/2
groove_center_y = width/2 + 0.001 # slightly in front of face to ensure cut
result = result.faces(">Y").workplane(centerOption="CenterOfMass").transformed(offset=(groove_center_x, 0, 0)).rect(groove_length, groove_height, centered=False).cutBlind(-width-0.01)
result.val().exportStl("MCTS_with_Const.stl")