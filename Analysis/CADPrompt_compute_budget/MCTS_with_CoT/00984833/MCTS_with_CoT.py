import cadquery as cq
# Base rectangle parameters
length = 0.475652
width_base = 0.049547
height = 0.317101
width_top = 0.198188
# Create base rectangle and extrude
result = cq.Workplane('XY').rect(length, width_base).extrude(height)
# Create top (narrower) rectangle, centered on top face, and extrude
result = result.faces('>Z').workplane().rect(length, width_top).extrude(height)
# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")