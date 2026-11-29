from cadquery import cq

# Create a rectangle with specific dimensions
rect = cq.Workplane("XY").rect(1.5, 0.40625).extrude(0.023438)

# Create three small cylindrical holes
hole1 = cq.Workplane("XY").circle(0.046875 / 2).extrude(-0.023438)
hole2 = cq.Workplane("XY").circle(0.046875 / 2).extrude(-0.023438)
hole3 = cq.Workplane("XY").circle(0.046875 / 2).extrude(-0.023438)

# Position the holes in a triangular formation
hole1 = hole1.translate((0.242188, 0.039062, 0))
hole2 = hole2.translate((1.5 - 0.242228 - 0.046875 / 2, 0.40625 - 0.039062 - 0.046875 / 2, 0))
hole3 = hole3.translate((1.5 - 0.242228 - 0.046875 / 2, 0.039062 + 0.046875 / 2, 0))

# Cut the holes from the rectangle
result = rect.cut(hole1).cut(hole2).cut(hole3)

# Translate the entire part so that the base of the rectangle aligns with the origin in the Z-axis
result = result.translate((0, 0, 0.023438 / 2))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")