import cadquery as cq
cylinder_height = 0.48649
cylinder_radius = 0.75
cutout_diameter = 0.243243243243244
cutout_radius = cutout_diameter / 2
result = cq.Workplane('XY').circle(cylinder_radius).extrude(cylinder_height)
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(cutout_diameter)
result.val().exportStl('MCTS_with_CoT.stl')