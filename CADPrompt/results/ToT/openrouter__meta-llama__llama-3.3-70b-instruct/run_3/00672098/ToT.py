from cadquery import cq

# Create a new CADQuery script
result = (cq.Workplane("XY")
           # Create a rectangular base
           .rect(0.337772, 0.75)
           .extrude(0.021792)
           # Subtract a smaller rectangle from the center of the base
           .faces("<Z")
           .rect(0.337772 - 2 * 0.01816, 0.75 - 2 * 0.01816)
           .cutThruAll()
           # Extrude the 'U' shaped sketch by a small amount
           .faces("<Z")
           .extrude(0.01)
           )

# Export the result as an STL file
result.val().exportStl("ToT.stl")