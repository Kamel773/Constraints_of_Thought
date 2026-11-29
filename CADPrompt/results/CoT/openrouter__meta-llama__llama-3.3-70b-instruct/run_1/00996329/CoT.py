from cadquery import cadquery as cq

# Define the dimensions of the bracket
width = 0.333333
height = 0.083333
length = 0.75 - height

# Create a new CadQuery assembly
assemb = cq.Assembly()

# Create a sketch of an 'L'
L_shape = (cq.Sketch()
              .segment((0,0), (width, 0))
              .segment((width, 0), (width, height))
              .segment((width, height), (0, height)))

# Extrude the 'L' shape to form the 3D bracket
L_brick = L_shape.extrude((length, 0, 0))

# Add the bracket to the assembly
assemb.add(L_brick)

# Save the output as an STL file
assemb.val().exportStl("CoT.stl")