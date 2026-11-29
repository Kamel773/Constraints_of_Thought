import cadquery as cq
# Create a base rectangle in the X-Y plane with dimensions 1.05 units in length and 0.375 units in width.
base_rect = cq.Workplane('XY').rect(1.05, 0.375)
# Extrude the base rectangle along the Z-axis to a height of 0.9 units.
base_solid = base_rect.extrude(0.9)
# Create two sketches of smaller rectangles with dimensions 0.6 units in length and 0.15 units in width.
smaller_rect = cq.Workplane('XY').rect(0.6, 0.15)
# Attach the smaller rectangle sketches to the left and right sides of the initial rectangle and extrude them.
groove1 = base_solid.faces('<X').workplane().moveTo(-0.225, 0).rect(0.6, 0.15).extrude(-0.9, combine=False)
groove2 = base_solid.faces('>X').workplane().moveTo(0.225, 0).rect(0.6, 0.15).extrude(-0.9, combine=False)
# Combine the base solid and the grooves to form the final solid.
result = base_solid.union(groove1).union(groove2)
result.val().exportStl("MCTS_with_CoT.stl")