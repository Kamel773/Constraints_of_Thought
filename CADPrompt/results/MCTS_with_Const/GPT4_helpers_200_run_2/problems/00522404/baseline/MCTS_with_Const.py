import cadquery as cq
base_length = 0.307377
base_width = 0.307377
base_height = 0.012295
body_length = 0.307377
body_width = 0.184426
body_height = 0.737705
# Create the square base on the XZ plane (CadQuery's 'XY' plane, extrude along Y)
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)
# Centered smaller rectangle for the pillar body
body_offset_y = base_height  # Start right above the base
result = result.workplane(offset=body_offset_y).rect(body_length, body_width).extrude(body_height)
result.val().exportStl("MCTS_with_Const.stl")