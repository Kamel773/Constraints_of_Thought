from cadquery import cq

# Create a new CadQuery object
result = (cq.Workplane("XY")
           # Create a rectangle with the given length and width
           .rect(0.74999, 0.73843)
           # Extrude the rectangle to the given height
           .extrude(0.11078)
           # Fillet the edges of the rectangle
           .fillet(0.038))

# Save the result to an STL file
result.val().exportStl("CoT.stl")