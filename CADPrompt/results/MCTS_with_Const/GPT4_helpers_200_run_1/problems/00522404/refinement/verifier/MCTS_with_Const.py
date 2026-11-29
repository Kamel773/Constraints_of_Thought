import cadquery as cq
base_length = 0.307377
base_width = 0.307377
base_height = 0.012295
pillar_length = 0.307377
pillar_width = 0.184426
pillar_height = 0.737705
# Create square base on XZ plane (i.e., workplane 'XZ', extrude along Y)
result = cq.Workplane('XZ').center(0, 0).rect(base_length, base_width).extrude(base_height)
# On top face, center the smaller rectangle, extrude upward along Y
result = result.faces('>Y').workplane(centerOption='CenterOfMass').rect(pillar_length, pillar_width).extrude(pillar_height)
result.val().exportStl("MCTS_with_Const.stl")
