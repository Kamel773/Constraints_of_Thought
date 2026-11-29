import cadquery as cq
# Dimensions
large_dia = 0.059646
large_height = 0.750036
small_dia = large_dia / 2
small_length = large_height * 5
# Create large cylinder
result = cq.Workplane("XY").circle(large_dia / 2).extrude(large_height)
# Create small, longer cylinder on the bottom face
result = result.faces("<Z").workplane().circle(small_dia / 2).extrude(-small_length)
result.val().exportStl("MCTS_with_Const.stl")