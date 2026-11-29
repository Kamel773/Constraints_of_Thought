# Import the necessary CadQuery module
from cadquery import cq

# Create a sketch of the rectangle and extrude it to the specified height
result = (cq.Workplane('XY').rect(0.75, 0.5).extrude(0.375))

# Sketch a semi-circle with a diameter of 0.5357 units on one of the longer sides of the rectangle
semi_circle = (cq.Workplane('XY').moveTo(0.75/2 -0.5357/2, 0).circle(0.5357/2).extrude(-0.375, combine=False))

# Negatively extrude this semi-circle to create a cutout in the original rectangular object
result = result.cut(semi_circle)

# Save the output with.val().exportStl("CoT.stl")
result.val().exportStl("CoT.stl")