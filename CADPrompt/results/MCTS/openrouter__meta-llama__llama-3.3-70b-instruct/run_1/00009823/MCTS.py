from cadquery import cq

# Sketch a hexagon with 6 sides, each side having a length of 1.5 units, on the X-Y plane.
hex_prism = (cq.Workplane("XY")
               .polygon(6, 1.5)
               # Extrude the hexagonal sketch to a height of 0.016238 units to create the 3D prism.
               .extrude(0.016238)
               # Position the resulting 3D hexagonal prism at the desired location and orientation in the 3D space.
               .translate((0, 0, 0))
              )

# Save the output with .val().exportStl("MCTS.stl")
hex_prism.val().exportStl("MCTS.stl")