import cadquery as cq
outer_diameter = 0.07812
inner_diameter = 0.046741
height = 0.75
z_translate = height / 2.0
outer_cyl = cq.Workplane('XY').circle(outer_diameter / 2).extrude(height)
hollow_cyl = outer_cyl.cut(cq.Workplane('XY').circle(inner_diameter / 2).extrude(height))
final_cyl = hollow_cyl.translate((0, 0, z_translate))
final_cyl.val().exportStl('MCTS_with_CoT.stl')