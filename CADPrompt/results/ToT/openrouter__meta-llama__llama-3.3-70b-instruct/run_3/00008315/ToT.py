from cadquery import cq

cq = cq
# Create a new CadQuery assembly
result = (cq.Workplane("XY")
           # Create a rectangular prism with specified dimensions
          .rect(0.75, 0.0075)
           # Extrude the rectangle to create a prism with the specified height
          .extrude(0.075))
# Save the output as an STL file
result.val().exportStl("ToT.stl")