import cadquery as cq
base_size = 1.5
margin = 0.05625
base_height = 0.023438
small_size = base_size - 2 * margin
result = cq.Workplane('XY').rect(base_size, base_size).extrude(base_height)
result = result.workplane(offset=base_height).rect(small_size, small_size).extrude(base_height)
result.val().exportStl('MCTS_with_CoT.stl')