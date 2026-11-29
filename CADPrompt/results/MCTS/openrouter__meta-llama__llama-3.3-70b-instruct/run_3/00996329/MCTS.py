from cadquery import cq

# Create a 2D sketch of the L-shaped bracket
L_bracket = (cq.Sketch()
              .segment((0, 0), (1/3, 0))
              .segment((1/3, 0), (1/3, 1/12))
              .segment((1/3,1/12), (0, 1/12))
              .segment((0, 1/12), (0, 0))
              .close()
               )

# Extrude the L-shaped sketch to a length of 2/3 units to form the 3D bracket
L_bracket = (cq.Workplane('XY').add(L_bracket).extrude(2/3))

# Position the L-shaped bracket in the desired orientation and location within the CAD environment
L_bracket = L_bracket.translate((0, 0, 0))

# Save the output as an STL file
L_bracket.val().exportStl("MCTS.stl")