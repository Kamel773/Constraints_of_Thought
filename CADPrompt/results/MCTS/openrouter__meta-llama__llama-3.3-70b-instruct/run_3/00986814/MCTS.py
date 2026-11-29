from cadquery import cq

# Create a sketch of the rectangle with dimensions of length 0.25 units and width 0.75 units.
rect = cq.Workplane("XY").rect(0.25, 0.75)

# Extrude the rectangle sketch to a height of 0.02 units to form the rectangular base.
base = rect.extrude(0.02)

# Draw two small circles on one end of the rectangle, ensuring they are next to each other, with each circle having a diameter of 0.07 units.
cyl1 = cq.Workplane("XY").moveTo(0.1, 0.35).circle(0.035).extrude(0.04)
cyl2 = cq.Workplane("XY").moveTo(0.1, 0.1).circle(0.035).extrude(0.04)

# Combine the base and the cylinders
result = base.union(cyl1).union(cyl2)

# Save the result as an STL file
result.val().exportStl("MCTS.stl")