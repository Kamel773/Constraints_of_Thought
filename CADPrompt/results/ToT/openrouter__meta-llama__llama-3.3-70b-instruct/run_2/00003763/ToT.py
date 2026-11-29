from cadquery import cq

# Create the first cylinder
result = (cq.Workplane("XY")
         .circle(0.096048)
         .extrude(0.248985)
           )

# Create the second cylinder
result = (result.faces("<Z")
         .workplane(centerOption="CenterOfMass", offset=0.248985)
         .circle(0.06651)
         .extrude(-0.220645)
           )

# Create the third cylinder
result = (result.faces("<Z")
         .workplane(centerOption="CenterOfMass", offset=0.02834)
         .circle(0.1253535)
         .extrude(-0.070261)
           )

# Create a small circular cut-out
cut = (cq.Workplane("XY")
         .transformed(rotate=(0,0,0), offset=(0,0,-0.539891/2))
         .circle(0.049333)
         .extrude(0.539891)
           )

# Cut the cut-out from the result
result = result.cut(cut)

# Save the result to an STL file
result.val().exportStl("ToT.stl")