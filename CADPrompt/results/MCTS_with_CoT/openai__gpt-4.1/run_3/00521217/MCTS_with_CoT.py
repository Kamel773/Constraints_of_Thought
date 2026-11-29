import cadquery as cq
large_diameter = 0.059646
large_height = 0.750036
small_diameter = large_diameter / 2
small_height = large_height * 5
large_cyl = cq.Workplane('XY').circle(large_diameter / 2).extrude(large_height)
small_cyl = cq.Workplane('XY').circle(small_diameter / 2).extrude(small_height).translate((0, 0, -small_height))
result = large_cyl.union(small_cyl)
result.val().exportStl('MCTS_with_CoT.stl')