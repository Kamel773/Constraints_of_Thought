from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY').rect(0.75, 0.5).extrude(0.375)

# Sketch a semi-circle with a diameter of 0.5357 units on one of the longer sides of the rectangle
semicircle = cq.Workplane('XY').circle(0.26785).extrude(0.375)

# Negatively extrude the semi-circle to create a cutout in the original rectangular object
result = result.cut(semicircle)

# Save the output with .val().exportStl("CoT.stl")
result.val().exportStl("CoT.stl")