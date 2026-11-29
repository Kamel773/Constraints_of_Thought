# Import the necessary library
from cadquery import cq

# Step 1: Sketch the base of the first trapezoidal prism
first_trapezoid = (cq.Sketch()
                   # Remove the 'tags' keyword argument from the rect method
                  .rect(1.11043, 0.625913)
                  .add(cq.Sketch()
                        # Remove the 'tags' keyword argument from the rect method
                       .rect(0.55953, 0.625913)
                       .vals()
                        )
                  .translate((1.11043 - 0.55953) / 2, 0)
                   )

# Step 2: Extrude the sketched base of the first trapezoid to a width of 1.0011 units
first_trapezoidal_prism = first_trapezoid.extrude(1.0011)

# Step 3: Sketch the base of the second trapezoidal prism
second_trapezoid = (cq.Sketch()
                     # Remove the 'tags' keyword argument from the rect method
                   .rect(1.27908, 0.75)
                   .add(cq.Sketch()
                          # Remove the 'tags' keyword argument from the rect method
                        .rect(0.619642, 0.75)
                        .vals()
                         )
                   .translate((1.27908 - 0.619642) / 2, 0)
                     )

# Step 4: Extrude the sketched base of the second trapezoid to a width of 0.201835 units, then translate and rotate it
second_trapezoidal_prism = (second_trapezoid
                          .extrude(0.201835)
                          .translate((1.11043 - 1.27908) / 2, 0, 0.625913)
                          .rotate((0, 0, 0), (0, 1, 0), -90))

# Combine the two trapezoidal prisms into a single object
result = first_trapezoidal_prism.union(second_trapezoidal_prism)

# Export the result as an STL file
result.val().exportStl("MCTS.stl")