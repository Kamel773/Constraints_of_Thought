from cadquery import cq

# Create a square block
result = (cq.Workplane("XY")
           .rect(0.990099, 0.415842)
           .extrude(0.990099)
           # Create a circular hole on the top surface
           .faces(">Z")
           .workplane()
           .circle(0.2359335)
           .extrude(-0.990099)
           # Create an annulus on the top surface
           .faces(">Z")
           .workplane()
           .circle(0.2585565)
           .circle(0.2359335)
           # Extrude the annulus upwards to form the hollow pipe
           .extrude(0.334158)
           # Translate the assembly
           .translate((0,0.207921, 0.025308))
           )

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")