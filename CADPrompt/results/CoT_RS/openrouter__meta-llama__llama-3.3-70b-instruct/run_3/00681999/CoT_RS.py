from cadquery import cq

# Create a new CadQuery object
result = (cq.Workplane("XY")
            .rect(10, 10)
            .cut(
                 cq.Workplane("XY").rect(5, 5).translate((5, 5))
             )
            .extrude(1)
            )

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")