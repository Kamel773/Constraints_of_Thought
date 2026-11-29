from cadquery import cq

# Step 1: Sketch a square with rounded corners
result = (cq.Workplane("XY")
           .rect(1.5, 1.5)
           .fillet(0.157235)
           .extrude(0.655147)  # Extrude before creating another workplane
           )

# Step 2: Sketch another square centered at the same point as the original square on the top surface
result = (result.faces(">Z")
           .workplane(centerOption='CenterOfMass')
           .rect(1.44759, 1.44759)
           .fillet(0.13103)
           .cutThruAll()  # Cut through the existing solid
           )

# Export the result as an STL file
result.val().exportStl("MCTS.stl")