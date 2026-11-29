from cadquery import cq

# Create the first trapezoidal prism
result = (cq.Workplane("XY")
           .rect(1.11043, 1.0011)
           .workplane(offset=0.625913)
           .rect(0.55953, 1.0011)
           .loft()
           )

# Create the second trapezoidal prism
second_trapezoid = (cq.Workplane("XY")
                   .rect(1.27908, 0.201835)
                   .workplane(offset=0.75)
                   .rect(0.619642, 0.201835)
                   .loft()
                   # Translate and rotate the second trapezoid to align with the first
                   .translate((0, -0.5 * (1.0011 - 0.201835), 0))
                   .rotate((0, 0, 0), (0, 0, 1), 0)
                   )

# Combine the two trapezoids
result = result.union(second_trapezoid)

# Export the result as an STL file
result.val().exportStl("ToT.stl")