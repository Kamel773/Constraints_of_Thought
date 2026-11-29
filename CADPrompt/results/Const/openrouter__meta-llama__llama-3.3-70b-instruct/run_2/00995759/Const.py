from cadquery import cq

# Create a rectangular base plate with specified dimensions.
rect = cq.Workplane("XY").rect(0.75, 0.5)

# Extrude the rectangular base plate to the specified height.
rect_extruded = rect.extrude(0.375)

# Sketch a semi-circle with a specified diameter on one of the longer sides of the rectangle.
semi_circle = cq.Workplane("XY").moveTo(0.75/2 - 0.5357/2, 0).circle(0.5357/2).extrude(-0.375)

# Negatively extrude the semi-circle to create a cutout in the original rectangular object.
result = rect_extruded.cut(semi_circle)

# Save the result as an STL file.
result.val().exportStl("Const.stl")