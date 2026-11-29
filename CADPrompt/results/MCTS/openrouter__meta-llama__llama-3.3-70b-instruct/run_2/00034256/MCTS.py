from cadquery import cq

# Create a U-shaped sketch
U_sketch = (cq.Sketch()
              .rect(0.75, 0.3)
              .vertices()
              .fillet(0.05)
              )

# Close the open part of the U-shape with a rectangle
U_sketch = (cq.Sketch()
              .rect(0.75, 0.3 + 0.45)
              .vertices()
              .fillet(0.05)
              )

# Extrude the closed U-shaped sketch to form a 3D object
result = (cq.Workplane("XY")
           .placeSketch(U_sketch)
           .extrude(0.15)
           )

# Add additional elements extending up to 0.45 units
result = (result
           .faces("<Z")
           .rect(0.75, 0.3)
           .extrude(0.45 - 0.15)
           )

# Add a fillet to the upper edges of the U-shaped clamping bracket
result = (result
           .edges(">Z")
           .fillet(0.05)
           )

# Save the result as an STL file
result.val().exportStl("MCTS.stl")