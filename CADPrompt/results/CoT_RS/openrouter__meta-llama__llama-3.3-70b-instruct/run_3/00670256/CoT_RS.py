from cadquery import cq

# Create a new CadQuery assembly
pipe = (cq.Workplane("XY")
         # Create a rectangle with the given dimensions
         .rect(0.1875- 2 * 0.014063, 0.1875- 2 * 0.014063)
         # Extrude the rectangle to create the pipe
         .extrude(0.75)
         # Create a smaller rectangle for the internal padding
         .faces("<Z")
         .rect(0.1875- 2 * 0.014063, 0.1875- 2 * 0.014063)
         .extrude(-0.75)
        )
# Rotate the pipe 90 degrees around the x-axis
rotated_pipe = pipe.rotate(cq.Vector(1, 0, 0), 90)
# Save the output as an STL file
rotated_pipe.val().exportStl("CoT_RS.stl")