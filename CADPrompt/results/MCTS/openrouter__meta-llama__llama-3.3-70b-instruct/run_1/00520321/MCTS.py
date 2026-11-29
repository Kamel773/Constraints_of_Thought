from cadquery import cq

# Create a rectangular prism with a length of 1.23418 units, a width of 0.617188 units, and a height of 0.75 units as the base of the Lego block.
rectangular_prism = (cq.Workplane("XY")
                    .rect(1.23418, 0.617188)
                    .extrude(0.75))

# Create two short cylinders with a height of 0.140625 units and a diameter of 0.380469 units
cylinder = (cq.Workplane("XY")
            .circle(0.380469 / 2)
            .extrude(0.140625))

# Position the two cylinders at the bottom of the rectangular prism, spaced apart by a distance that includes a padding of 0.118359 units from the edges of the length of the prism and aligned with the center of the prism.
cylinder1 = cylinder.translate((-(1.23418 - 2 * 0.118359 - 0.380469) / 2, 0, 0))
cylinder2 = cylinder.translate(((1.23418 - 2 * 0.118359 - 0.380469) / 2, 0, 0))

# Combine the rectangular prism and the two positioned cylinders into a single solid object to form the complete Lego block shape.
lego_block = (rectangular_prism
              .union(cylinder1)
              .union(cylinder2))

# Save the output with.val().exportStl("MCTS.stl")
lego_block.val().exportStl("MCTS.stl")