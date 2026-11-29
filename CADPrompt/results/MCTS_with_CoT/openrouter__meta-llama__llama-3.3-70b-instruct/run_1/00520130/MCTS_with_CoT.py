import cadquery as cq
# Create a rectangle in the X-Y plane with dimensions 1.05 units in length and 0.375 units in width.
rect = cq.Workplane('XY').rect(1.05, 0.375)
# Extrude the rectangle along the Z-axis to a height of 0.9 units.
base = rect.extrude(0.9)
# Create two sketches of smaller rectangles, each with dimensions 0.6 units in length and 0.15 units in width.
small_rect = cq.Workplane('XY').rect(0.6, 0.15)
# Attach these sketches to the left and right sides of the initial rectangle and extrude them to create the grooves.
groove1 = base.faces('<X').workplane().rect(0.6, 0.15).extrude(-0.9, combine=False)
groove2 = base.faces('>X').workplane().rect(0.6, 0.15).extrude(-0.9, combine=False)
# Combine all the solids to form the final object.
result = base.union(groove1).union(groove2)
# Export the final solid using.val().exportStl().
result.val().exportStl("MCTS_with_CoT.stl")