from cadquery import cq

# Create a sketch of a square with dimensions 1.5 units by 1.5 units as the base of the object.
result = (cq.Workplane("XY")
           .rect(1.5, 1.5)  # Create a rectangle with dimensions 1.5 units by 1.5 units
           .extrude(0.023438)  # Extrude the base sketch to a height of 0.023438 units
           )

# Create a new sketch of a square with dimensions 1.5 - 0.05625 - 0.05625 units by 1.5 - 0.05625 - 0.05625 units, centered at the same position as the original square,
# to serve as the base for the top square.
result = (result
           .workplane(offset=0.023438).rect(1.5 - 0.05625 - 0.05625, 1.5 - 0.05625 - 0.05625).extrude(0.023438)
           )

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")