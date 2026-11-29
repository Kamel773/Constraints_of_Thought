import cadquery as cq
outer_diameter = 0.75
inner_diameter = 0.3125
length = 1.5
cylinder = cq.Workplane("YZ").cylinder(length, outer_diameter/2, centered=(True, True, True))
hollow = cq.Workplane("YZ").cylinder(length + 0.01, inner_diameter/2, centered=(True, True, True))
result = cylinder.cut(hollow)
result.val().exportStl("MCTS_with_Const.stl")