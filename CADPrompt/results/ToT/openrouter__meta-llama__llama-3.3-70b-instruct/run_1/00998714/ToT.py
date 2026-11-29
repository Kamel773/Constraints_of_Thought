from cadquery import cq

# Create a new CADQuery script
result = (
    cq.Workplane("XY")
   .moveTo(0.464758, 0)
   .lineTo(0, -0.809016)
   .lineTo(-0.464758, 0)
   .close()
   .extrude(0.3)  # First, extrude the shape to create a solid
   .faces("<Z")  # Select the top face of the solid
   .circle(0.309838)  # Create a circle on the top face
   .cutThruAll()  # Cut through the solid
)

# Export the result as an STL file
result.val().exportStl("ToT.stl")