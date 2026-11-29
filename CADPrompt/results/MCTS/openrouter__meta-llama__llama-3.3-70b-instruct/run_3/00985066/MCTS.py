from cadquery import cq

# Step 1: Sketch a block U-shaped object with the specified dimensions
result = (cq.Workplane("XY")
            # Create the horizontal section
          .rect(1.175, 0.3)
            # Create the upright columns
          .union(
                cq.Workplane("XY")
              .rect(0.05, 0.35).translate((0, -0.025))
                .extrude(0.7)
            )
          .union(
                cq.Workplane("XY")
              .rect(0.05, 0.35).translate((1.125, -0.025))
                .extrude(0.7)
            )
            # Extrude the U-shaped sketch
          .extrude(0.025)
           # Create the upright columns
          )

# Save the result to an STL file
result.val().exportStl("MCTS.stl")