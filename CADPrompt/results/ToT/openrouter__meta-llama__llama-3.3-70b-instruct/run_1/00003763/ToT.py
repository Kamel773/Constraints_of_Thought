from cadquery import cq

# Create the first cylinder
result = (cq.Workplane("XY")
           .circle(0.096048, forConstruction=False)
           .extrude(0.248985)
           )

# Create the second cylinder
result = (result.faces("<Z")
           .workplane(centerOption="CenterOfMass", offset=0.248985)
           .circle(0.06651, forConstruction=False)
           .extrude(-0.220645)
           )

# Create the third cylinder
result = (result.faces("<Z")
           .workplane(centerOption="CenterOfMass", offset=0.02834)
           .circle(0.1253535, forConstruction=False)
           .extrude(-0.070261)
           )

# Create a small circular cut-out
cutout = (cq.Workplane("XY")
           .circle(0.049333, forConstruction=False)
           .extrude(-0.539891)
           )

# Subtract the cut-out from the assembly
result = result.cut(cutout)

# Export the result as an STL file
result.val().exportStl("ToT.stl")