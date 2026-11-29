from cadquery import cq

# Create a sketch of a square with dimensions 1.5 units by 1.5 units.
result = (cq.Workplane("XY")
             .rect(1.5, 1.5)  # Create a rectangle with dimensions 1.5x1.5
             .extrude(0.023438)  # Extrude to a height of 0.023438 units
            )

# Create a new sketch of a square with dimensions reduced by a margin of 0.05625 units on each side,
# centered at the same position as the original square.
smaller_square = (cq.Workplane("XY")
                   .rect(1.5 - 0.05625 - 0.05625, 1.5 - 0.05625 - 0.05625)  # Create a smaller rectangle
                   .extrude(0.023438)  # Extrude to the same height
                  )

# Combine the two squares to create the final 3D object.
result = result.union(smaller_square)

# Save the output as an STL file.
result.val().exportStl("MCTS.stl")