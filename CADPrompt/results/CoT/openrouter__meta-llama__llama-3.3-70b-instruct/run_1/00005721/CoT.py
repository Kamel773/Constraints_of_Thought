from cadquery import cq

# Define the points of the triangle
p1 = (-0.865, -0.25, 0)
p2 = (0.865, -0.25, 0)
p3 = (0, 0.73113, 0)

# Create a new CadQuery workplane
wp = cq.Workplane('XY').moveTo(p1[0], p1[1]).lineTo(p2[0], p2[1]).lineTo(p3[0], p3[1]).close()

# Extrude the triangle
result = wp.extrude(0.00472)

# Save the result as an STL file
result.val().exportStl("CoT.stl")