from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY').rect(0.75, 0.5).extrude(0.375)

# Sketch a semi-circle with a diameter of 0.5357 units on one of the longer sides of the rectangle
result = result.faces('>Z').workplane().moveTo(0.75/2 - 0.5357/2, 0).circle(0.5357/2).extrude(-0.375, combine=False)

# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")