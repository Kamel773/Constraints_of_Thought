import cadquery as cq
# Create the base sketch and extrude it
base = cq.Workplane('XY').rect(0.5, 0.75).extrude(0.15)
# Create the upper sketch and extrude it, positioning it at one end of the base
upper = cq.Workplane('XY').rect(0.5, 0.35).extrude(0.15)
# Combine the base and upper sections
combined = base.union(upper)
# Position the upper section on top of the base
assembled = cq.Workplane('XY').add(combined).translate((0, 0.2, 0.15))
# Create a circular hole through the center of the upper block
hole = cq.Workplane('XY').circle(0.1).extrude(0.3)
# Position the hole at the center of the upper block
positioned_hole = hole.translate((0, -0.2, 0.15))
# Subtract the hole from the assembled solid
result = assembled.cut(positioned_hole)
# Adjust the position of the entire model to align with the origin
final_result = result.translate((0, 0, -0.15))
# Export the final solid as an STL file
final_result.val().exportStl("MCTS_with_CoT.stl")