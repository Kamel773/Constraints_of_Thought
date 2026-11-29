import cadquery as cq
outer_diameter = 1.5
inner_diameter = 1.45232
height = 0.01463
outer_cyl = cq.Workplane('XY').circle(outer_diameter / 2).extrude(height)
inner_cyl = cq.Workplane('XY').circle(inner_diameter / 2).extrude(height)
result = outer_cyl.cut(inner_cyl)
result.val().exportStl('MCTS_with_Const.stl')