from cadquery import cq

# Step 1: Sketch the first trapezoidal prism's base
first_trapezoid = (cq.Sketch()
                  .segment((0, 0), (1.11043, 0))
                  .segment((1.11043, 0), (0.55953, 1))
                  .segment((0.55953, 1), (0, 1))
                  .segment((0, 1), (0, 0))
                  .finalize())

# Step 2: Extrude the first trapezoidal prism's base to form the first right trapezoidal prism
first_prism = (cq.Workplane("XY")
              .placeSketch(first_trapezoid)
              .extrude(1.0011))

# Step 3: Sketch the second trapezoidal prism's base
second_trapezoid = (cq.Sketch()
                   .segment((0, 0), (1.27908, 0))
                   .segment((1.27908, 0), (0.619642, 1))
                   .segment((0.619642, 1), (0, 1))
                   .segment((0, 1), (0, 0))
                   .finalize())

# Step 4: Extrude the second trapezoidal prism's base and attach to the first trapezoidal prism
second_prism = (cq.Workplane("XY")
               .placeSketch(second_trapezoid)
               .extrude(0.201835))

# Combine the two prisms
result = first_prism.union(second_prism)
result.val().exportStl("MCTS.stl")