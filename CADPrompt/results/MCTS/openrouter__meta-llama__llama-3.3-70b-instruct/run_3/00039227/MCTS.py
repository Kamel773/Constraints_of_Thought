from cadquery import cq

# Create a cylinder with a diameter of 1.27949 units as the base shape.
result = cq.Workplane("XY").circle(1.27949 / 2).extrude(1)

# Create a rectangle in the center of the cylinder's base with a length of 0.787604 units and a width of 0.506095 units.
rect = cq.Workplane("XY").rect(0.787604 / 2, 0.506095 / 2).extrude(-0.1)

# Cut out the rectangular shape from the center of the cylinder to create the desired empty rectangle.
result = result.cut(rect)

# Position the resulting cylinder with the cut-out rectangle in the desired location and orientation in the CAD environment.
# Since no specific location or orientation is given, we will just export the result as is.
result.val().exportStl("MCTS.stl")