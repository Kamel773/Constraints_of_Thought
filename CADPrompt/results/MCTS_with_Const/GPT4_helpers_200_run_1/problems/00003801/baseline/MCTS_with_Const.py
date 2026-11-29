import cadquery as cq
outer_diameter = 1.5
height = 0.09494
hole_diameter = 0.93038
result = cq.Workplane('XY').circle(outer_diameter / 2).extrude(height)
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diameter, height)
result.val().exportStl('MCTS_with_Const.stl')