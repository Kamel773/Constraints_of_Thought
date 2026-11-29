import cadquery as cq
outer_diameter = 0.75
inner_diameter = 0.3125
length = 1.5
result = cq.Workplane('YZ').circle(outer_diameter/2).circle(inner_diameter/2).extrude(length)
result.val().exportStl('MCTS_with_Const.stl')