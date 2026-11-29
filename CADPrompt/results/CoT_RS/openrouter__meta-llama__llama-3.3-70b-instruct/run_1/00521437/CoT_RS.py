from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY').rect(0.03547, 1.27689).extrude(0.14188)

# Sketch two symmetric rectangles
result = result.faces('>Z').workplane().rect(0.03547, 0.5677508).extrude(-0.094585)
result = result.faces('>Z').workplane().rect(0.03547, 0.5677508).translate((0, 0.047292 + 0.5677508)).extrude(-0.094585)

# Translate the final part
result = result.translate((0, 0.111555, -0.14188 / 2))

# Save the output as an STL file
result.val().exportStl('CoT_RS.stl')