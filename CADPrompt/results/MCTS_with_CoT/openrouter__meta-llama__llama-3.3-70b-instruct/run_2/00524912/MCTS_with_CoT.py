import cadquery as cq
# Create the larger rectangle
larger_rectangle = cq.Workplane("XY").rect(0.416808, 0.033235).extrude(0.75)

# Create the smaller rectangle
smaller_rectangle = (cq.Workplane("YZ")
                    .rect(0.065736, 0.211685)
                    .extrude(0.411987)
                    .translate((0, 0.033235 / 2 + 0.0065309, 0))
                    .rotateAboutCenter((0, 0, 1), 90))

# Combine the larger rectangle and the smaller rectangle into a single solid object
result = larger_rectangle.union(smaller_rectangle)

# Add a fillet to the edge where the smaller rectangle connects to the larger rectangle
result = result.fillet(0.01)

# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")