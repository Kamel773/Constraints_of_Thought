from cadquery import cq

t1 = (cq.Workplane("XY")
      .rect(1.11043/2, 1.0011/2)
      .workplane(offset=0.625913)
      .rect(0.55953/2, 1.0011/2)
      .loft())

t2 = (cq.Workplane("XY")
      .rect(1.27908/2, 0.201835/2)
      .workplane(offset=0.75)
      .rect(0.619642/2, 0.201835/2)
      .loft())

# Attach the second trapezoid to one side of the first trapezoid
result = t1.union(t2.translate((1.11043/2 + 1.27908/2, 0, 0)).rotate((0,0,0)))

# Save the result as an STL file
result.val().exportStl("CoT.stl")