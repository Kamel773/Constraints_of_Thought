from cadquery import cq

cq = cq
# Create a hollow cylinder
result = (cq.Workplane("XY")
           .circle(0.3513375, forConstruction=True)
           .circle(0.302228)
           .extrude(0.75)
           )
# Cut out a sector of the hollow cylinder by removing a box-shaped section
result = (result.faces("<Z")
           .workplane(-0.375)
           .rect(0.702675, 0.75)
           .cutBlind(0.702675)
           )
# Save the output as an STL file
result.val().exportStl("ToT.stl")