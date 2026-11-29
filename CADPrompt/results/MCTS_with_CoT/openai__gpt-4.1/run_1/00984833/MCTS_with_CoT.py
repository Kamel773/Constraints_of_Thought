import cadquery as cq
base_length = 0.475652
base_width = 0.049547
extrude_height = 0.317101
upper_width = 0.198188
# Create the base rectangle and extrude
base = cq.Workplane('XY').rect(base_length, base_width).extrude(extrude_height)
# Create the upper, narrower rectangle and extrude on top, centered
upper = base.faces('>Z').workplane().rect(base_length, upper_width).extrude(extrude_height)
result = upper
result.val().exportStl("MCTS_with_CoT.stl")