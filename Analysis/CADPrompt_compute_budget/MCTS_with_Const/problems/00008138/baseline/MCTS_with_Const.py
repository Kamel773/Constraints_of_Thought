import cadquery as cq
outer_diameter = 0.07812
inner_diameter = 0.046741
height = 0.75
z_translate = height / 2
result = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height).faces("<Z").workplane().hole(inner_diameter)
result = result.translate((0, 0, z_translate))
result.val().exportStl("MCTS_with_Const.stl")