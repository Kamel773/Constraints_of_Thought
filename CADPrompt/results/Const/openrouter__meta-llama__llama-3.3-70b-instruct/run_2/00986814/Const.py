from cadquery import cq

# Create a rectangular base plate
rect = cq.Workplane("XY").rect(0.25, 0.75)

# Extrude the rectangle to the specified height
dimensions = rect.extrude(0.02)

# Draw two small circles on one end of the rectangle
circle1 = cq.Workplane("XY").circle(0.07 / 2).translate((0, 0.75 / 2 - 0.07 / 2, 0))
circle2 = cq.Workplane("XY").circle(0.07 / 2).translate((0, 0.75 / 2 + 0.07 / 2, 0))

# Extrude the circles upwards to form two small cylinders
cylinder1 = circle1.extrude(0.04)
cylinder2 = circle2.extrude(0.04)

# Ensure the cylinders are placed on one side of the rectangle
result = dimensions.union(cylinder1).union(cylinder2)

# Save the output with .val().exportStl("Const.stl")
result.val().exportStl("Const.stl")