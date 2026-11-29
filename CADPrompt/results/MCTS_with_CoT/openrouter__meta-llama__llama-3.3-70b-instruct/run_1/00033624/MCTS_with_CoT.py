import cadquery as cq
# Create a base sketch for the rectangle with the specified length and width
result = cq.Workplane("XY").rect(0.21429, 0.75)
# Extrude the base sketch to the specified height of 0.21429 units
result = result.extrude(0.21429)
# Create two cylindrical holes with a diameter of 0.05371 units, positioned close to each end of the rectangle with a padding of 0.048699 units from the edges
result = result.faces("+Z").fillet(0.01)
hole1 = cq.Workplane("XY").moveTo(0.048699 + 0.026855, 0.375).circle(0.026855).extrude(-0.21429)
hole2 = cq.Workplane("XY").moveTo(0.21429 - 0.048699 - 0.026855, 0.375).circle(0.026855).extrude(-0.21429)
result = result.cut(hole1)
result = result.cut(hole2)
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")