from cadquery import cq

# Create a sketch of the base rectangle with a length of 0.475652 units and a width of 0.049547 units.
result = (cq.Workplane("XY")
           .rect(0.475652, 0.049547)
           .extrude(0.317101)
           # Create a sketch of the second rectangle with a length of 0.475652 units and a width of 0.198188 units, centered at the same position as the original rectangle.
           .workplane(offset=0.317101)
           .rect(0.475652, 0.198188)
           .extrude(0.317101)
           )

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")