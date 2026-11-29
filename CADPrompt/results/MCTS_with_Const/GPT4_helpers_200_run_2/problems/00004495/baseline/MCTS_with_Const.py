import cadquery as cq
outer_diameter = 0.85714
inner_diameter = 0.535714
height = 0.75
result = cq.Workplane('XY').circle(outer_diameter / 2).circle(inner_diameter / 2).extrude(height)
pass
result.val().exportStl('MCTS_with_Const.stl')
