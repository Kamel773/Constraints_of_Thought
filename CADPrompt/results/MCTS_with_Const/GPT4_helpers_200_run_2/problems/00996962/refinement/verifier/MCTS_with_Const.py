import cadquery as cq
length = 1.5
width = 1.37143
thickness = 0.078171
groove_length = 0.085714
groove_height = thickness
groove_left_offset = 0.685714
result = cq.Workplane('XY').rect(length, width).extrude(thickness)
groove_center_x = -length/2 + groove_left_offset + groove_length/2
groove_center_y = width/2 + 1e-4
groove_origin = (groove_center_x, groove_center_y, thickness/2)
result = result.faces('>Y').workplane(origin=groove_origin).rect(groove_length, groove_height, centered=False).cutBlind(-width-1e-3)
result.val().exportStl('MCTS_with_Const.stl')