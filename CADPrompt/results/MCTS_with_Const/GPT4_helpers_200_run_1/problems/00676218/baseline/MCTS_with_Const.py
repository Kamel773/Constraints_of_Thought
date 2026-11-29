import cadquery as cq
# Base square
base_length = 1.5
base_height = 0.023438
base = cq.Workplane("XY").rect(base_length, base_length).extrude(base_height)
# Top (smaller) square
margin = 0.05625
small_length = base_length - 2 * margin  # 1.3875
small_height = 0.023438
top = cq.Workplane("XY").rect(small_length, small_length).extrude(small_height).translate((0, 0, base_height))
# Combine base and top
result = base.union(top)
result.val().exportStl("MCTS_with_Const.stl")