from cadquery import cq

# Define the dimensions
width = 0.333333
height = 0.083333
length = 0.75 - height

# Create a new CadQuery object
result = cq.Workplane("XY").rect(width, height).extrude(length)

# Create the L-shape by adding another rectangle
result = result.union(cq.Workplane("XY").rect(length, height).extrude(height).translate((0, -height, 0)))

# Save the result to an STL file
result.val().exportStl("CoT.stl")