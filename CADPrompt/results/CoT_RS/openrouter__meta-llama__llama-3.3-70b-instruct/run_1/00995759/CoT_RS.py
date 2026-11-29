from cadquery import cq

# Create a sketch of the rectangle
rect = cq.Workplane("XY").rect(0.75, 0.5)

# Extrude the rectangle to the specified height
obj = rect.extrude(0.375)

# Sketch a semi-circle with a diameter of 0.5357 units on one of the longer sides of the rectangle
semicircle = cq.Workplane("XY").moveTo(0.75/2 -0.5357/2, 0).circle(0.5357/2).extrude(-0.375, combine=False)

# Negatively extrude this semi-circle to create a cutout in the original rectangular object
result = obj.cut(semicircle)

# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")