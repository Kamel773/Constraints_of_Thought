from cadquery import cq

# Create a 2D sketch of the pentagon-like shape using the given coordinates for the vertices.
result = (cq.Workplane("XY")
           .polyline([(0, 0), (0.725228, 0), (0.932436, 0.725228/4 + 0.0155),
                      (1.05676, 0.725228/2), (0.932436, 0.725228 - (0.725228/4 + 0.0155)),
                      (0.725228, 0.725228), (0, 0.725228)])
           .close()
           .extrude(0.103604)
           .translate((0, 0, 0))
           .rotate((0, 0, 0), (0, 0, 1), 0)
           )

# Export the result to an STL file
result.val().exportStl("MCTS.stl")