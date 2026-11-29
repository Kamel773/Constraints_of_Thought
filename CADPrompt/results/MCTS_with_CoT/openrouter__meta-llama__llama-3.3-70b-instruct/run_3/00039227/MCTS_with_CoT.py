import cadquery as cq
# Create a cylinder with a diameter of 1.27949 units.
result = cq.Workplane("XY").circle(1.27949 / 2).extrude(1)
# Create a rectangle in the center of the cylinder with a length of 0.787604 units and a width of 0.506095 units.
rectangle = cq.Workplane("XY").rect(0.787604 / 2, 0.506095 / 2, centered=True)
# Extrude the rectangle to create a hole in the center of the cylinder.
hole = rectangle.extrude(1)
# Align the hole created by the extruded rectangle with the center of the cylinder and subtract it from the cylinder.
result = result.cut(hole)
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")