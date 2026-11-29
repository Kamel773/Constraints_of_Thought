from cadquery import cq

cq = cq
# Create a 3D rectangular object
result = (cq.Workplane("XY")
           .rect(1.5, 0.016304)
           .extrude(1.22283)
           # Create three cylindrical holes
           .faces(">Z")
           .workplane()
           .center(0.433378, 0)
           .hole(0.130435 / 2, 1.22283)
           .center(0.433378 + 0.195652, 0)
           .hole(0.130435 / 2, 1.22283)
           .center(0.433378 + 0.195652 * 2, 0)
           .hole(0.130435 / 2, 1.22283)
           )

# Save the output as an STL file
result.val().exportStl("ToT.stl")