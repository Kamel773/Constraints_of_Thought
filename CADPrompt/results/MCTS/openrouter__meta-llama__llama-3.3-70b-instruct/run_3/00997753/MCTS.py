from cadquery import cq

# Step 1: Sketch a square with rounded corners
result = (cq.Workplane("XY")
         .rect(1.5, 1.5)
         .fillet(0.157235)
         .extrude(0.655147)  # Extrude after fillet
           )

# Step 2: Sketch another square centered at the same point as the original square on the top surface
inner_square = (cq.Workplane("XY")
              .rect(1.44759, 1.44759)
              .fillet(0.13103)
              .extrude(0.655147)  # Extrude before cut
                )

# Negatively extrude is not possible. Cut the inner square from the result
result = result.cut(inner_square.val())

# Translate the object vertically by half the height of the extrusion to center it properly
result = result.translate((0, 0, 0.655147 / 2))

# Export the final object as an STL file
result.val().exportStl("MCTS.stl")