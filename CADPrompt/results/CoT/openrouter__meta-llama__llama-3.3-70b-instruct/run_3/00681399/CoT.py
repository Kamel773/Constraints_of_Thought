from cadquery import cq

# Create a square block
result = (cq.Workplane("XY").rect(0.990099, 0.415842).extrude(0.990099)
           # Sketch a circle on the top surface and perform a negative extrusion
           .faces(">Z").workplane().circle(0.471867/2).cutThruAll()
           # Sketch an annulus on the top surface
           .faces(">Z").workplane().circle(0.517113/2).circle(0.471867/2).extrude(0.334158)
           # Adjust the entire assembly
           .translate((0, -0.207921, 0.025308)))

# Save the output as an STL file
result.val().exportStl("CoT.stl")