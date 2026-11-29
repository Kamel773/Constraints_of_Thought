from cadquery import cq

# Create a sketch of the rectangle with dimensions of length 0.25 units and width 0.75 units.
rect = cq.Workplane("XY").rect(0.25, 0.75)

# Extrude the rectangle sketch to a height of 0.02 units to form the base of the object.
base = rect.extrude(0.02)

# Draw two small circles on one end of the rectangle, ensuring they are next to each other, with diameters of 0.07 units to represent the bases of the cylinders.
cyl1 = cq.Workplane("XY").circle(0.035).extrude(0.04)
cyl2 = cq.Workplane("XY").translate((0.1, 0, 0)).circle(0.035).extrude(0.04)

# Combine the base and the cylinders to form the final object.
obj = base.union(cyl1).union(cyl2)

# Save the output with.val().exportStl("MCTS.stl")
obj.val().exportStl("MCTS.stl")