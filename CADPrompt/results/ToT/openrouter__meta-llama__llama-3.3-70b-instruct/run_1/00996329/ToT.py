from cadquery import cq

# Define the dimensions of the bracket
width = 0.333333
height = 0.083333
length = 0.75 - height

# Create a new CadQuery object
result = cq.Workplane("XY").rect(width, height).extrude(length)

# Create an L-shaped sketch and extrude it to form the 3D bracket
L_shape = (cq.Workplane("XY")
             .moveTo(0, 0)
             .lineTo(width, 0)
             .lineTo(width, height)
             .lineTo(0, height)
             .close()
             .extrude(length))

# Save the result as an STL file
L_shape.val().exportStl("ToT.stl")