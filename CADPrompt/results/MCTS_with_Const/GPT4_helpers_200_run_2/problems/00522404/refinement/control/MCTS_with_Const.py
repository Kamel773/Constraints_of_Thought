import cadquery as cq
base_length = 0.307377
base_width = 0.307377
base_height = 0.012295
body_length = 0.307377
body_width = 0.184426
body_height = 0.737705
# Create the square base on the XZ (XY in CadQuery) plane
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)
# Create the main body of the pillar, centered, extruded along +Y, starting at top of base
result = result.workplane(offset=base_height).rect(body_length, body_width).extrude(body_height)
result.val().exportStl("MCTS_with_Const.stl")
