from cadquery import cq

# Define the dimensions of the bracket
width = 0.333333
height = 0.083333
length = 0.75 - height

# Create a new CadQuery object
result = cq.Workplane("XY").rect(width, height).extrude(length)

# Create an L-shaped sketch and extrude it to form the bracket
L_shape = (cq.Workplane("XY")
             .moveTo(0, 0)
             .lineTo(width, 0)
             .lineTo(width, height)
             .lineTo(0, height)
             .close()
             .extrude(length))

# Combine the two parts of the L-bracket
bracket = result.union(L_shape)

# Save the result to an STL file
bracket.val().exportStl("CoT_RS.stl")