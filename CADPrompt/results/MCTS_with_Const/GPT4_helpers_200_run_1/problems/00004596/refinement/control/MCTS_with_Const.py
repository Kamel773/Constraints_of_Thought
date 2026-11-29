import cadquery as cq
outer_diameter = 0.75
inner_diameter = 0.3125
length = 1.5
outer_cyl = cq.Workplane('YZ').circle(outer_diameter/2).extrude(length)
inner_cyl = cq.Workplane('YZ').circle(inner_diameter/2).extrude(length)
result = outer_cyl.cut(inner_cyl)
result.val().exportStl("MCTS_with_Const.stl")