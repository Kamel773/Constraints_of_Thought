import cadquery as cq
outer_radius = 0.75
height = 0.48649
hole_diameter = 0.243243243243244
cylinder = cq.Workplane('XY').circle(outer_radius).extrude(height)
result = cylinder.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diameter, height)
result.val().exportStl("MCTS_with_Const.stl")