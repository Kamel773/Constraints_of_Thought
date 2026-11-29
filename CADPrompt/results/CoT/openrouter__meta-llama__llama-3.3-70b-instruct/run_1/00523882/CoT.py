from cadquery import cq

def create_trapezoidal_prisms():
    # Create the first trapezoidal prism
    trap1 = (cq.Workplane("XY")
              .rect(1.11043/2, 1.0011)
              .workplane(offset=0.625913)
              .rect(0.55953/2, 1.0011)
              .loft())
              
    # Create the second trapezoidal prism
    trap2 = (cq.Workplane("XY")
              .rect(1.27908/2, 0.201835)
              .workplane(offset=0.75)
              .rect(0.619642/2, 0.201835)
              .loft())
              
    # Translate and rotate the second trapezoid to align properly with the first trapezoid
    trap2 = trap2.translate((1.11043/2 - 1.27908/2, 0, 0))
              
    # Combine the two trapezoidal prisms
    result = trap1.union(trap2)
              
    return result

result = create_trapezoidal_prisms()
print(result.val().exportStl("CoT.stl"))