from cadquery import cq

cq = cq
# Create a new CAD query object
result = (cq.Workplane("XY")
           # Create a workplane in the XY plane
           .circle(0.75)
           # Create a circle with radius 0.75 units (diameter 1.5 units)
           .extrude(0.375)
           # Extrude the circle to create a cylinder with height 0.375 units
           .faces(">Z")
           # Select the top face of the cylinder
           .workplane()
           # Create a new workplane on the top face
           .circle(0.1186095)
           # Create a circle with radius 0.1186095 units (diameter 0.237219 units)
           .cutThruAll()
           # Cut through the entire cylinder
           )
# Save the result as an STL file
result.val().exportStl("ToT.stl")