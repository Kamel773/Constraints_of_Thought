from cadquery import cq

# Step 1: Sketch the outer trapezoid shape
outer_trapezoid = (cq.Sketch()
                  .rect(0.75, 0.340821)
                  .translate((0, 0.117823))
                   )

outer_trapezoid = outer_trapezoid.union(cq.Sketch()
                       .rect(0.75, 0.340821 - 2 * 0.117823)
                       .translate((0, 0.340821 - 0.117823))
                         )

# Step 2: Extrude the sketched outer trapezoid
solid_trapezoid = (cq.Workplane("XY")
                .placeSketch(outer_trapezoid)
                .extrude(0.031444)
                   )

# Step 3: Sketch the inner trapezoid shape for the hole
inner_trapezoid = (cq.Sketch()
                .rect(0.75 - 2 * 0.047166, 0.340821 - 2 * 0.047166)
                .translate((0.047166, 0.047166 + 0.117823))
                  )

inner_trapezoid = inner_trapezoid.union(cq.Sketch()
                     .rect(0.75 - 2 * 0.047166, 0.340821 - 2 * 0.047166 - 2 * (0.117823 - 0.047166))
                     .translate((0.047166, 0.340821 - 0.117823 + 0.047166))
                       )

# Step 4: Extrude the inner trapezoid sketch through the solid outer trapezoid
result = (solid_trapezoid
       .faces("<Z")
       .workplane()
       .placeSketch(inner_trapezoid)
       .cutBlind(0.031444)
          )

# Save the result as an STL file
result.val().exportStl("MCTS.stl")