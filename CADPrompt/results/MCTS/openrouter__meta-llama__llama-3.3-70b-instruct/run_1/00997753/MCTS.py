from cadquery import cq

cq.Workplane = cq.Workplane
# Create a sketch of a square with rounded corners
result = (cq.Workplane("XY")
          .rect(1.5, 1.5)
          .fillet(0.157235)
          .extrude(0.655147)
          .faces(">Z")  # Select the top face
          .rect(1.44759, 1.44759)
          .fillet(0.13103)
          .cutThruAll()
          .translate((0, 0, -0.655147/2)))

# Save the result to an STL file
result.val().exportStl("MCTS.stl")