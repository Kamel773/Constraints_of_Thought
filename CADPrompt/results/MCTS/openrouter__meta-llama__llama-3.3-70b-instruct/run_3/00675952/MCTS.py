# Import the necessary library
from cadquery import cq

# Step 1: Sketch a trapezoid with a base length of 1.49593 units, a top length of 0.910569 units, and a height of 0.382114 units, then position it centered and shifted 0.026423 units along the x-axis.
trapezoid_base = (cq.Workplane("XY")
                     # Create the base of the trapezoid
                   .rect(1.49593, 0.382114)
                   .translate((0.026423, 0))
                    .extrude(0.1)  # Extrude to create a solid
                     )

trapezoid_top = (cq.Workplane("XY")
                  # Create the top of the trapezoid
                .rect(0.910569, 0.382114)
                .translate((0.026423, 0))
                 .extrude(0.1)  # Extrude to create a solid
                  )

trapezoid = trapezoid_base.union(trapezoid_top)

# Step 2: Extrude the trapezoidal face to a width of 0.589754 units to form the prism.
prism = trapezoid.extrude(0.589754)

# Step 3: Align the extruded prism with the global coordinate system to ensure accurate dimensioning and positioning.
result = prism

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")