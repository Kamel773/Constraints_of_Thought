from cadquery import cq

# Define the dimensions
width = 0.333333
height = 0.083333
length = 0.75 - height

# Create a new CadQuery assembly
L_bracket = cq.Workplane('XY').rect(width, height).extrude(length)

# Create the L-shape by adding another rectangle
L_bracket = L_bracket.union(cq.Workplane('XY').rect(width, length).extrude(height).translate((0, height, 0)))

# Save the output as an STL file
L_bracket.val().exportStl("CoT_RS.stl")