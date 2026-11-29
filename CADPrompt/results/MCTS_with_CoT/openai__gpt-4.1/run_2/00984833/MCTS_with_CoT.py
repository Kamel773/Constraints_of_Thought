import cadquery as cq
base_length = 0.475652
base_width = 0.049547
base_height = 0.317101
top_length = 0.475652
top_width = 0.198188
top_height = 0.317101
# Create base rectangle and extrude
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)
# Create second rectangle, centered, and extrude upwards from top face
result = result.faces('>Z').workplane().rect(top_length, top_width).extrude(top_height)
result.val().exportStl("MCTS_with_CoT.stl")