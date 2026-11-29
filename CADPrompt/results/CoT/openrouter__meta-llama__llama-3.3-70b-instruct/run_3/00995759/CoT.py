from cadquery import cq

# Create a sketch of the rectangle
rect = cq.Workplane("XY").rect(0.75, 0.5)

# Extrude the rectangle to the specified height
rect_obj = rect.extrude(0.375)

# Sketch a semi-circle with a diameter of 0.5357 units on one of the longer sides of the rectangle
semi_circle = cq.Workplane("XY").circle(0.26785).extrude(0.01, both=True)

# Negatively extrude this semi-circle to create a cutout in the original rectangular object
result = rect_obj.cut(semi_circle.translate((0, -0.25, 0)))

# Save the output with .val().exportStl("CoT.stl")
result.val().exportStl("CoT.stl")