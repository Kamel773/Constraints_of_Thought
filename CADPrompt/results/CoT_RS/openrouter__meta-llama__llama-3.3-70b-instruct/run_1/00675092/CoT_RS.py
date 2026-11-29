from cadquery import cq

triangle = (cq.Workplane("ZX")
             .lineTo(0.75, 0)
             .lineTo(0, 0.75)
             .close()
             .extrude(-0.03))
# Save the result to an STL file
triangle.val().exportStl("CoT_RS.stl")