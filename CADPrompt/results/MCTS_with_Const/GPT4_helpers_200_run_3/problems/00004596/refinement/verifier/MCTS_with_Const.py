import cadquery as cq
outer_diameter = 0.75
inner_diameter = 0.3125
length = 1.5
cylinder = cq.Workplane("YZ").cylinder(length, outer_diameter/2, centered=(True, True, True))
hole = cq.Workplane("YZ").cylinder(length + 0.02, inner_diameter/2, centered=(True, True, True))
result = cylinder.cut(hole)
result.val().exportStl("MCTS_with_Const.stl")