from cadquery import cq

t = cq.Workplane("XY").rect(0.75, 0.340821).extrude(0.031444)

t = t.faces("+Z").fillet(0.01)

# Create a trapezoidal hole within the first trapezoid
hole = (cq.Workplane("XY")
       .rect(0.75 - 2 * 0.047166, 0.340821 - 2 * 0.047166)
       .extrude(0.031444, combine=False))

# Extrude this hole through the trapezoid to create the final 3D object with a trapezoidal recess
result = t.cut(hole)

# Save the output with .val().exportStl("CoT.stl")
result.val().exportStl("CoT.stl")