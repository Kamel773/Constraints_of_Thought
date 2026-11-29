from cadquery import cq

# Sketch a rhombus with a length of 0.375 units and a width of 0.11438 units.
result = (cq.Workplane("XY")
            .rect(0.375, 0.11438)
            .extrude(0.75)
            .fillet(0.01)
             )

# Position the extruded rhombus in a standard orientation for further processing or analysis.
result = result.translate((0, 0, 0))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")