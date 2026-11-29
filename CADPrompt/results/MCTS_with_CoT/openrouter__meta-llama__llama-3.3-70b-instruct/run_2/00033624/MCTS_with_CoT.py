import cadquery as cq
# Create a rectangle with the specified dimensions as the base sketch.
result = cq.Workplane("XY").rect(0.21429, 0.75)
# Extrude the base sketch to the specified height of 0.21429 units.
result = result.extrude(0.21429)
# Create two cylindrical holes with a diameter of 0.05371 units, positioned close to each end of the rectangle with a padding of 0.048699 units from the edges.
hole1 = cq.Workplane("XY").circle(0.05371/2).extrude(0.21429).translate([0.048699 + 0.05371/2, 0.75/2, 0])
hole2 = cq.Workplane("XY").circle(0.05371/2).extrude(0.21429).translate([0.21429 - 0.048699 - 0.05371/2, 0.75/2, 0])
# Perform a boolean subtraction operation to remove the cylindrical holes from the extruded rectangle.
result = result - hole1 - hole2
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")