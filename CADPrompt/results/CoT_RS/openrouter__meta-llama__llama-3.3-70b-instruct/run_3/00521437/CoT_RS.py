from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.03547, 1.27689).extrude(0.14188)

# Sketch two symmetric rectangles
result = (result.faces("+Z").workplane().rect(0.03547, 0.5677508).extrude(-0.094585)
                   .translate((-(1.27689/2 - 0.5677508/2 - 0.047292), 0, 0))
                   .union(result.faces("+Z").workplane().rect(0.03547, 0.5677508).extrude(-0.094585)
                           .translate(((1.27689/2 - 0.5677508/2 - 0.047292), 0, 0))))

# Translate the final part
result = result.translate((0, 0.111555, 0.14188/2))

# Export the result as an STL file
result.val().exportStl("CoT_RS.stl")