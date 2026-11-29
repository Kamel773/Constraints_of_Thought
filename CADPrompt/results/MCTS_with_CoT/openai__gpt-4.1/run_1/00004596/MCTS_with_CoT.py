import cadquery as cq
outer_diameter = 0.75
length = 1.5
outer_radius = outer_diameter / 2
result = cq.Workplane("XY").cylinder(length, outer_radius, centered=(True, True, True), direct=(1, 0, 0))
inner_diameter = 0.3125
inner_radius = inner_diameter / 2
result = result.cut(cq.Workplane("XY").cylinder(length + 0.02, inner_radius, centered=(True, True, True), direct=(1, 0, 0)))
result.val().exportStl("MCTS_with_CoT.stl")