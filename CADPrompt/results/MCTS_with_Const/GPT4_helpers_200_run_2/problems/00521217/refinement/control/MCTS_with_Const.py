import cadquery as cq
large_diameter = 0.059646
large_height = 0.750036
small_diameter = large_diameter / 2
small_height = large_height * 5
result = cq.Workplane("XY").circle(large_diameter / 2).extrude(large_height)
result = result.faces("<Z").workplane().circle(small_diameter / 2).extrude(-small_height)
result.val().exportStl("MCTS_with_Const.stl")