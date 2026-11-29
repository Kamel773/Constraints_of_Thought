from cadquery import cq

# Step 1: Sketch a block U-shaped object
result = (cq.Workplane("XY")
            # Draw the horizontal section
           .rect(1.175, 0.3)
            # Extrude the U-shaped sketch
           .extrude(0.025)
            # Draw and extrude the upright columns
           .faces("<Z")
           .rect(0.05, 0.35).translate((0, -0.025)).extrude(0.725 - 0.025)
           .union(
                cq.Workplane("XY")
               .rect(0.05, 0.35).translate((1.175 - 0.05, -0.025)).extrude(0.725 - 0.025)
            )
           )
# Save the output as an STL file
result.val().exportStl("MCTS.stl")