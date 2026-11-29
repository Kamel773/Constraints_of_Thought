from cadquery import cq

# Create a hollow right-angled triangle sketch
triangle = (cq.Sketch()
             .segment((0, 0), (0.037173, 0))
             .segment((0.037173, 0), (0, 0.759401))
             .segment((0, 0.759401), (0, 0))
             .close()
               )

# Extrude the hollow right-angled triangle sketch to form the 3D object
rack = (cq.Workplane("XY")
       .placeSketch(triangle)
       .extrude(0.015931)
         )

# Position the 3D triangular rack in a standard orientation
rack = rack.translate((0, 0, 0.015931 / 2))

# Export the 3D object as an STL file
rack.val().exportStl("MCTS.stl")