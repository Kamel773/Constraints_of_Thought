from cadquery import cq

# Create a square block
result = (cq.Workplane("XY")
             .rect(0.990099, 0.415842)
             .extrude(0.990099)
             # Create a circular hole
             .faces(">Z")
             .workplane()
             .circle(0.2359335)
             .extrude(-0.990099)
             # Create an annulus
             .faces(">Z")
             .workplane()
             .circle(0.2585565)
             .circle(0.2359335)
             # Extrude the annulus to form the hollow pipe
             .extrude(0.334158)
             # Adjust the entire assembly
             .translate((0, -0.207921, 0.025308))
             )

# Export the result to an STL file
result.val().exportStl("ToT.stl")