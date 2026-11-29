import cadquery as cq
main_diameter = 0.059646
main_height = 0.750036
small_diameter = main_diameter / 2
small_height = main_height * 5
main_cyl = cq.Workplane('XY').circle(main_diameter / 2).extrude(main_height)
small_cyl = cq.Workplane('XY').circle(small_diameter / 2).extrude(small_height)
small_cyl = small_cyl.translate((0, 0, -small_height))
result = main_cyl.union(small_cyl)
result.val().exportStl("MCTS_with_CoT.stl")