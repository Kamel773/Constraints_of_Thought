from cadquery import cq

# Define the dimensions of the bracket
width = 0.333333
height = 0.083333
length = 0.75 - height

# Create a new CadQuery object
result = cq.Workplane('XY').rect(width, height)
result = result.union(cq.Workplane('XY').rect(height, length).translate((0, height, 0)).extrude(0.01))

# Extrude the sketch to form the 3D bracket
result = result.extrude(0.01)

# Save the result to an STL file
result.val().exportStl("CoT.stl")