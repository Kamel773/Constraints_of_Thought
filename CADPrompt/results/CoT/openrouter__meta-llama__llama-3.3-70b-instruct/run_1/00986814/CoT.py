from cadquery import cq

# Create a sketch of the rectangle
rect = cq.Workplane("XY").rect(0.25, 0.75)

# Extrude the rectangle to the specified height
rect = rect.extrude(0.02)

# Draw two small circles on one end of the rectangle
cyl1 = cq.Workplane("XY").circle(0.035).translate((0.1, 0.35, 0))
cyl2 = cq.Workplane("XY").circle(0.035).translate((0.1, 0.4, 0))

# Extrude the circles upwards by the cylinder's height to form two small cylinders on the rectangle
cyl1 = cyl1.extrude(0.04)
cyl2 = cyl2.extrude(0.04)

# Combine the rectangle and the two cylinders
result = rect.union(cyl1).union(cyl2)

# Save the result as an STL file
result.val().exportStl("CoT.stl")