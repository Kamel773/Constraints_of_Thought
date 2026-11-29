import cadquery as cq
base_length = 1.5
base_height = 0.023438
margin = 0.05625
small_length = base_length - 2 * margin
small_height = 0.023438
base = cq.Workplane("XY").rect(base_length, base_length).extrude(base_height)
top = cq.Workplane("XY").rect(small_length, small_length).extrude(small_height).translate((0, 0, base_height))
result = base.union(top)
result.val().exportStl("MCTS_with_Const.stl")