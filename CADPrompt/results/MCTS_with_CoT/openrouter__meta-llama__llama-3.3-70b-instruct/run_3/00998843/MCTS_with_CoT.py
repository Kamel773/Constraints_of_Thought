import cadquery as cq
# Create the base sketch and extrude it
base = cq.Workplane('XY').rect(0.5, 0.75).extrude(0.15)
# Create the upper sketch and extrude it, positioning it at one end of the base
upper = cq.Workplane('XY').rect(0.5, 0.35).extrude(0.15)
# Combine the base and upper blocks
tiered_object = base.union(upper)
# Create a circular hole through the center of the upper block
hole = cq.Workplane('XY').circle(0.1).extrude(0.3)
# Position the hole at the center of the upper block and subtract it from the tiered object
result = tiered_object.cut(hole.val().translate((0, -0.2, 0)))
# Adjust the position of the model to align its geometric center with the origin
result = result.translate((0, 0, -0.15))
# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")