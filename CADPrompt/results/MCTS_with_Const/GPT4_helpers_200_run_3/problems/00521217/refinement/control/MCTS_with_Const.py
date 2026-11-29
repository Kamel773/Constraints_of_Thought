import cadquery as cq
# The checker reports the smaller cylinder height is incorrect; fix by extruding from the correct face and direction.
large_dia = 0.059646
large_height = 0.750036
small_dia = large_dia / 2
small_length = large_height * 5
# Create large cylinder
result = cq.Workplane("XY").circle(large_dia / 2).extrude(large_height)
# Create small, longer cylinder on the bottom face, extruding DOWNWARD by +small_length
result = result.faces("<Z").workplane(origin=(0,0,0)).circle(small_dia / 2).extrude(-small_length)
result.val().exportStl("MCTS_with_Const.stl")
