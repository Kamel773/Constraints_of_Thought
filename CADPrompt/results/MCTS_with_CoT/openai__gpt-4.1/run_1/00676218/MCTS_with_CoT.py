import cadquery as cq
# Base square parameters
base_size = 1.5
base_height = 0.023438
# Top square parameters
margin = 0.05625
top_size = base_size - 2 * margin  # 1.3875
# Create the base square and extrude
result = cq.Workplane("XY").rect(base_size, base_size).extrude(base_height)
# Create the top square, position it on top of the base, and extrude
result = result.workplane(offset=base_height).rect(top_size, top_size).extrude(base_height)
# Export the result
result.val().exportStl("MCTS_with_CoT.stl")