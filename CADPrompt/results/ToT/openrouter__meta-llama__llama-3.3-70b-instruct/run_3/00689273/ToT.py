from cadquery import cq

cq = cq
# Create a short, wide cylinder
result = (cq.Workplane("XY")
           .circle(0.325804 / 2)
           .extrude(0.651607)
           )
# Add a rectangular block to the cylinder
result = (result.faces(">Z")
           .workplane()
           .center(0, 0)
           .rect(0.201998 / 2, 0.839006 / 2)
           .extrude(0.065161)
           )
# Export the result to an STL file
result.val().exportStl("ToT.stl")