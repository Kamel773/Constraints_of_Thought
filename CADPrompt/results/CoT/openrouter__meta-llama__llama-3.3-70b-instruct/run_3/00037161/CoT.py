from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY').rect(1.5, 1.5).extrude(0.0255)

# Create a smaller empty rectangle in the center of the square
result = result.faces('<Z').rect(0.12, 0.24).cutThruAll()

# Save the output as an STL file
result.val().exportStl("CoT.stl")