from cadquery import cq

# Create a U-shaped sketch
U_sketch = (cq.Sketch()
               .rect(0.75, 0.3)
               .vertices()
               .fillet(0.05)
               )

# Fill in the empty space of the U-shape and close the open part with a rectangle
U_sketch = (cq.Sketch()
               .rect(0.75, 0.3 + 0.45)
               .vertices()
               .fillet(0.05)
               )

# Extrude the U-shaped sketch to form a 3D object with a height of 0.15 units for the base
U_shape = (cq.Workplane("XY")
            .placeSketch(U_sketch)
            .extrude(0.15)
            )

# Add additional elements, such as clamping features, on top of the extruded base
clamping_feature = (cq.Workplane("XY")
                   .rect(0.1, 0.1)
                   .extrude(0.3)
                   )

# Position the clamping feature on top of the extruded base
U_shape = (U_shape
            .faces("<Z")
            .workplane()
            .placeSketch(cq.Sketch().rect(0.1, 0.1))
            .extrude(0.3)
            )

# Save the output as an STL file
U_shape.val().exportStl("MCTS.stl")