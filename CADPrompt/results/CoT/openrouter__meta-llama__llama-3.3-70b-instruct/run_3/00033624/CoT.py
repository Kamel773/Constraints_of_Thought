from cadquery import cq

# Create a long rectangle with a length of 0.21429units, a width of 0.75 units, and a height of0.21429 units
rect = cq.Workplane("XY").rect(0.21429, 0.75).extrude(0.21429)

# Create two cylindrical holes each with a diameter of0.05371units
hole1 = cq.Workplane("XY").circle(0.05371/2).extrude(0.21429)
hole2 = cq.Workplane("XY").circle(0.05371/2).extrude(0.21429)

# Position the holes close to each end of the rectangle, ensuring there is a padding of 0.048699units from the edges of the rectangle to the center of the holes
hole1 = hole1.translate((0.048699 + 0.05371/2,0, 0))
hole2 = hole2.translate((0.21429 - 0.048699 - 0.05371/2, 0, 0))

# Subtract the holes from the rectangle
result = rect - hole1 - hole2

# Save the result as an STL file
result.val().exportStl("CoT.stl")