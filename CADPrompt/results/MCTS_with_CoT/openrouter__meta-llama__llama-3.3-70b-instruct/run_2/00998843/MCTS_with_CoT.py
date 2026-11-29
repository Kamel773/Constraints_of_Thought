import cadquery as cq
# Create the base sketch and extrude it to form the lower block
base_sketch = cq.Workplane('XY').rect(0.5, 0.75).extrude(0.15)
# Create the upper sketch and extrude it to form the upper block
upper_sketch = cq.Workplane('XY').rect(0.5, 0.35).extrude(0.15)
# Position the upper block on top of the lower block at one end
assembled_blocks = base_sketch.union(upper_sketch.translate((0, -0.2, 0.15)))
# Create a circular hole through the center of the upper block
hole = cq.Workplane('XY').circle(0.1).extrude(-0.3)
# Position the hole at the center of the upper block and cut it through both blocks
final_solid = assembled_blocks.cut(hole.translate((0, -0.2, 0.075)))
# Adjust the position of the model so its geometric center aligns with the origin
final_solid = final_solid.translate((0, 0, -0.075))
# Export the final solid as an STL file
final_solid.val().exportStl("MCTS_with_CoT.stl")