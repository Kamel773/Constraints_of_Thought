from cadquery import cq

cq = cq
# Create a new CadQuery assembly
result = (cq.Workplane("XY")
           # Sketch the thin rectangle
           .rect(0.75, 0.0018)
           # Sketch the first square
           .union(cq.Workplane("XY")
                  .moveTo(0.750021, 0.0018)
                  .rect(0.021, 0.021))
           # Sketch the second square
           .union(cq.Workplane("XY")
                  .moveTo(0.75 - 0.0192, 0.0018 + 0.021)
                  .rect(0.0192, 0.0192))
           # Extrude the sketch to a depth of 0.84 units
           .extrude(0.84))

# Save the result as an STL file
result.val().exportStl("CoT.stl")