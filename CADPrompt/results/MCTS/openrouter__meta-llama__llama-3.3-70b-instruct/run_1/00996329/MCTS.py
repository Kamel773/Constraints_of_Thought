from cadquery import cq

# Create a 2D sketch of the L-shaped bracket
L_bracket = (cq.Sketch()
           .segment((0, 0), (0.333333, 0))
           .segment((0.333333, 0), (0.333333, 0.083333))
           .segment((0.333333, 0.083333), (0, 0.083333))
           .close()
             )

# Extrude the L-shaped sketch to a length of 0.666667 units
L_bracket = (cq.Workplane("XY")
           .add(L_bracket)
           .extrude(0.666667)
             )

# Position the L-shaped bracket in a suitable location
L_bracket = L_bracket.translate((0, 0, 0))

# Export the L-shaped bracket as an STL file
L_bracket.val().exportStl("MCTS.stl")