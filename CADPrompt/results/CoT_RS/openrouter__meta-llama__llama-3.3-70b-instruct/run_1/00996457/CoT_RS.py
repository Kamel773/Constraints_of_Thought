from cadquery import Assembly, Color, cq
# Create a new CadQuery assembly
assembly = Assembly()
# Create a sketch of two overlapping circles
result = (cq.Workplane("XY")
           .circle(0.489821).translate((0.260308/2,0))
           .circle(0.489821).translate((-0.260308/2,0))
           .circle(0.319623).translate((0.260308/2,0))
           .circle(0.319623).translate((-0.260308/2,0))
           .combine()
           .extrude(0.006808)
           )
# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")