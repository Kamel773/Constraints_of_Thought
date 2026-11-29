from cadquery import cq

# Create the first cylinder
result = (cq.Workplane("XY").circle(0.096048).extrude(0.248985))

# Create the second cylinder and connect it to the center of the first cylinder's base
result = (result.faces("<Z").workplane().circle(0.06651).extrude(0.220645))

# Create the third cylinder and connect it to the center of the second cylinder's other base
result = (result.faces(">Z").workplane().circle(0.1253535).extrude(0.070261))

# Create a small circular cut-out through the entire assembly
cutout = (cq.Workplane("XY").circle(0.049333).extrude(0.539891))

# Subtract the cut-out from the assembly
result = result.cut(cutout)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")