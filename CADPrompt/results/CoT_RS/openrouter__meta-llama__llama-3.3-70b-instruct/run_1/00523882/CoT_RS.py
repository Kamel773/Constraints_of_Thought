from cadquery import cq

# Create the first trapezoidal prism
result = (cq.Workplane("XY")
          .rect(1.11043/2, 1.0011)
          .workplane(offset=0.625913)
          .rect(0.55953/2, 1.0011)
          .loft())

# Create the second trapezoidal prism
second_trapezoid = (cq.Workplane("XY")
                  .rect(1.27908/2, 0.201835)
                  .workplane(offset=0.75)
                  .rect(0.619642/2, 0.201835)
                  .loft())

# Attach the second trapezoid to one side of the first trapezoid
result = result.union(second_trapezoid.translate((1.11043/2 + 1.27908/2, 0, 0)))

# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")