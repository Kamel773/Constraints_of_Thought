from cadquery import cq

# Step 1: Sketch a hexagon with 6 sides, each having a length of 1.5 units, on the X-Y plane as the base of the prism.
hex_prism = (cq.Workplane("XY")
               .polygon(6, 1.5)
               # Step 2: Extrude the hexagonal base sketch to a height of 0.016238 units to form the prism.
               .extrude(0.016238)
               # Step 3: Position the hexagonal prism at the desired coordinates in 3D space to finalize its location.
               .translate((0, 0, 0))
              )

# Save the output with .val().exportStl("MCTS.stl")
hex_prism.val().exportStl("MCTS.stl")