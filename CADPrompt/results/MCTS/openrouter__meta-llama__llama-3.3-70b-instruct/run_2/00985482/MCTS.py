from cadquery import cq

# Step 1: Sketch the trapezoid shape with the specified dimensions
trapezoid_sketch = (cq.Sketch()
                    .rect(0.75, 0.340821)
                    .vertices()
                    .fillet(0.16366)
                    .fillet(0.117823)
                    )

# Step 2: Extrude the sketched trapezoid to the specified extrusion height
trapezoid_solid = (cq.Workplane("XY")
                   .placeSketch(trapezoid_sketch)
                   .extrude(0.031444)
                   )

# Step 3: Sketch the smaller trapezoid for the hole, offset from the edges of the original trapezoid
hole_sketch = (cq.Sketch()
                .rect(0.75 - 2 * 0.047166, 0.340821 - 2 * 0.047166)
                .vertices()
                .fillet(0.16366 - 0.047166)
                .fillet(0.117823 - 0.047166)
                )

# Extrude the hole through the trapezoid to create the final 3D object with a trapezoidal recess
result = (trapezoid_solid
           .faces("+Z")
           .workplane()
           .placeSketch(hole_sketch)
           .cutThruAll()
           )

# Save the output as an STL file
result.val().exportStl("MCTS.stl")