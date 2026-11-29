from cadquery import cq

cq = cq
# Define the length, width, and height of the pipe
length = 0.1875
width = 0.1875
height = 0.75
# Define the internal padding
padding = 0.014063
# Create a workplane to build the pipe
pipe = (cq.Workplane("XY")
       # Create a rectangle with the given dimensions and internal padding
       .rect(length + 2 * padding, width + 2 * padding)
       # Extrude the rectangle to create the pipe
       .extrude(height)
       # Create a smaller rectangle to subtract from the pipe and create the internal space
       .faces("+Z")
       .rect(length, width)
       # Subtract the smaller rectangle from the pipe
       .cutThruAll()
       # Rotate the pipe 90 degrees around the x-axis
       .rotate((1, 0, 0), (0, 0, 0), 90)
      )
# Save the pipe as an STL file
pipe.val().exportStl("ToT.stl")