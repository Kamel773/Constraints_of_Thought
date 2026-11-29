from cadquery import cq

# Create a rectangle with the given dimensions and extrude it
rect = (cq.Workplane("XY")
           .rect(0.21429, 0.75)
           .extrude(0.21429))

# Create two cylindrical holes
hole1 = (cq.Workplane("XY")
           .moveTo(0.048699 + 0.05371/2, 0.048699)
           .circle(0.05371/2)
           .extrude(-0.21429))

hole2 = (cq.Workplane("XY")
           .moveTo(0.21429 - 0.048699 - 0.05371/2, 0.048699)
           .circle(0.05371/2)
           .extrude(-0.21429))

# Subtract the holes from the rectangle
result = rect - hole1 - hole2

# Save the result as an STL file
result.val().exportStl("CoT.stl")