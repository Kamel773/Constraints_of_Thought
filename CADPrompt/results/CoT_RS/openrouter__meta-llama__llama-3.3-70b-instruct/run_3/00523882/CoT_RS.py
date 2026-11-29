
from cadquery import cq

# Create the first trapezoidal prism
result = (cq.Workplane("XY")
           .rect(1.11043/2, 1.0011)
           .workplane(offset=0.625913, invert=True)
           .rect(0.55953/2, 1.0011)
           .loft()
           )

# Create the second trapezoidal prism
second_trapezoid = (cq.Workplane("XY")
                   .rect(1.27908/2, 0.201835)
                   .workplane(offset=0.75, invert=True)
                   .rect(0.619642/2, 0.201835)
                   .loft()
                   # Translate and rotate to align with the first trapezoid
                   .translate((0.5*(1.11043 - 1.27908), 0))
                   )

# Combine the two trapezoids
result = result.union(second_trapezoid)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")
   