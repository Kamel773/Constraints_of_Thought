import cadquery as cq
base_diameter = 0.38527
base_height = 0.256849
second_diameter = 0.256849
second_height = 0.493151
result = cq.Workplane('XY').circle(base_diameter/2).extrude(base_height)
second_cyl = cq.Workplane('XY').center(0, 0).circle(second_diameter/2).extrude(second_height)
result = result.union(second_cyl.translate((0, 0, -second_height)))
result.val().exportStl("MCTS_with_Const.stl")