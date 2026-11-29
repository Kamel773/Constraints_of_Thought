from cadquery import cq

# Create the first cylinder
result = (cq.Workplane("XY")
           .circle(0.75)
           .extrude(0.06)
           )

# Create the second cylinder
result2 = (cq.Workplane("XY")
            .circle(0.375)
            .extrude(0.375)
            )

# Cut off a small rectangle from the first cylinder
result = (result
           .faces(">Z")
           .workplane()
           .rect(0.21, 0.45)
           .cutThruAll()
           .translate((0.375 - 0.12 - 0.105, 0))
           )

# Combine the two cylinders and subtract the cut from the first cylinder
final_result = result - result2

# Save the result to an STL file
final_result.val().exportStl("CoT.stl")