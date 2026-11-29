from cadquery import cq

# Create a sketch of a rectangle with a length of 0.75 units and a width of 0.4 units.
rect = cq.Workplane("XY").rect(0.75, 0.4)

# Extrude the sketch to a height of 0.2375 units to create the rectangular object.
obj = rect.extrude(0.2375)

# Create a circular hole at the center of the rectangular object with a diameter of 0.11875 units.
cyl = cq.Workplane("XY").circle(0.11875/2).extrude(0.2375)
result = obj.cut(cyl)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")