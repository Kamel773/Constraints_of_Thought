from cadquery import cq

# Create a new CadQuery assembly
result = (cq.Workplane('XY').polyline([(0.6147, 0), (1.500795, 0), (0.886095, 0.354438), (0, 0.354438), (0.6147, 0)])
                    .close().extrude(0.425326))

# Draw a square inside the extruded parallelogram
square = cq.Workplane('XY').rect(0.306589, 0.25874).center((0.6147+1.500795)/2, 0.354438/2).extrude(-0.425326)

# Subtract the square from the extruded parallelogram to create a hole
result = result.cut(square)

# Save the result as an STL file
result.val().exportStl("CoT.stl")