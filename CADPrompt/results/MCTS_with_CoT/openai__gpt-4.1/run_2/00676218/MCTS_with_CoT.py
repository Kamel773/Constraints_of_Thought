import cadquery as cq

# Base square sketch and extrusion
base_length = 1.5
base_height = 0.023438
result = cq.Workplane("XY").rect(base_length, base_length).extrude(base_height)

# Smaller square sketch and extrusion on top of base
margin = 0.05625
small_length = base_length - 2 * margin  # 1.5 - 0.1125 = 1.3875
result = result.faces("+Z").workplane().rect(small_length, small_length).extrude(base_height)

result.val().exportStl("MCTS_with_CoT.stl")