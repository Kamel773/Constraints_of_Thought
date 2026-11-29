import cadquery as cq
base_length = 0.307377
base_width = 0.307377
base_height = 0.012295
body_length = 0.307377
body_width = 0.184426
body_height = 0.737705
result = cq.Workplane('XZ').rect(base_length, base_width).extrude(base_height)
result = result.faces('>Y').workplane(centerOption='CenterOfBoundBox').rect(body_length, body_width).extrude(body_height)
result.val().exportStl('MCTS_with_Const.stl')