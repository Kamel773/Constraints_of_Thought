from cadquery import cq

# Create a U-shaped sketch
U_shaped_sketch = (cq.Sketch()
                     .rect(0.75, 0.3)
                     .vertices()
                     .fillet(0.05)
                      )

# Extrude the U-shaped sketch to form a 3D object
U_shaped_bracket = (cq.Workplane("XY")
                      .placeSketch(U_shaped_sketch)
                      .extrude(0.15)
                       # Add additional elements extending up to 0.45 units
                      .faces("<Z")
                      .fillet(0.05)
                       )

# Add additional elements extending up to 0.45 units
U_shaped_bracket = (U_shaped_bracket
                      .faces("<Z")
                      .workplane(offset=0.15)
                      .rect(0.75 + 0.45, 0.3 + 0.45)
                      .extrude(0.3)
                       )

# Add a fillet to the upper edges of the U-shaped clamping bracket
U_shaped_bracket = (U_shaped_bracket
                      .faces(">Z")
                      .fillet(0.05)
                       )

# Save the output as an STL file
U_shaped_bracket.val().exportStl("MCTS.stl")