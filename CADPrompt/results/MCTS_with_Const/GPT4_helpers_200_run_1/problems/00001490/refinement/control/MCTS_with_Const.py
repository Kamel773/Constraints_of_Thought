import cadquery as cq
cylinder_height = 0.48649
cylinder_radius = 0.75
hole_diameter = 0.243243243243244
result = cq.Workplane('XY').circle(cylinder_radius).extrude(cylinder_height).faces('>Z').workplane().hole(hole_diameter, depth=cylinder_height)
result.val().exportStl('MCTS_with_Const.stl')