from cadquery import cq

cq = cq
# Create a new assembly
result = (cq.Workplane("XY")
           # Create a sketch of a rectangle
          .rect(0.75, 0.4)
           # Extrude the sketch to create a 3D object
          .extrude(0.2375)
           # Add a circular hole at the center of the rectangle
          .faces("<Z")
          .hole(0.059375))

# Save the result to an STL file
result.val().exportStl("ToT.stl")