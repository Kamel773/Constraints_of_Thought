import cadquery as cq
# Create a base rectangle in the X-Y plane with dimensions 1.05 units in length and 0.375 units in width.
base_rectangle = cq.Workplane('XY').rect(1.05, 0.375)
# Extrude the base rectangle along the Z-axis to a height of 0.9 units.
base_solid = base_rectangle.extrude(0.9)
# Create two sketches of smaller rectangles with dimensions 0.6 units in length and 0.15 units in width.
smaller_rectangle = cq.Workplane('XY').rect(0.6, 0.15)
# Attach the sketches of smaller rectangles to the left and right sides of the initial rectangle and extrude them.
groove1 = base_solid.faces('<X').workplane().center(0.525, 0).rect(0.6, 0.15).extrude(-0.9)
groove2 = base_solid.faces('>X').workplane().center(-0.525, 0).rect(0.6, 0.15).extrude(-0.9)
# Combine the base solid and the grooves to create the final solid.
result = base_solid.union(groove1).union(groove2)
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")