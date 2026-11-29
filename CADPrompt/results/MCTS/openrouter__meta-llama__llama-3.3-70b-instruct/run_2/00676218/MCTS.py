from cadquery import cq

# Create a sketch of a square with dimensions 1.5 units by 1.5 units
result = (cq.Workplane("XY")
              .rect(1.5, 1.5)
              .extrude(0.023438)
              )

# Create a sketch of a smaller square with dimensions reduced by a margin of 0.05625 units on each side
smaller_square = (cq.Workplane("XY")
                   .rect(1.5 - 0.05625 - 0.05625, 1.5 - 0.05625 - 0.05625)
                   .extrude(0.023438)
                   )

# Combine the two squares into a single object
result = result.union(smaller_square)

# Export the result as an STL file
result.val().exportStl("MCTS.stl")