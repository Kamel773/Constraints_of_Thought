import cadquery as cq
length = 1.5
width = 1.37143
thickness = 0.078171
groove_length = 0.085714
groove_height = thickness
groove_left_offset = 0.685714
# Create base plate
result = cq.Workplane("XY").rect(length, width).extrude(thickness)
# Groove position: starts 0.685714 from left edge, so center x is:
groove_center_x = -length/2 + groove_left_offset + groove_length/2
# Groove is cut from front face ("+Y"), so use that face
# Move workplane to groove_center_x
result = result.faces(">Y").workplane(origin=(groove_center_x, width/2, thickness/2)).rect(groove_length, groove_height, centered=False).cutBlind(-width-0.01)
result.val().exportStl("MCTS_with_Const.stl")