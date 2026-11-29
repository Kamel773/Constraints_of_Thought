from cadquery import cq

# Create a rectangle with specific dimensions and extrude it to a height
result = (cq.Workplane("XY")
           .rect(1.5, 0.40625)
           .extrude(0.023438)
           )

# Create three small cylindrical holes
holes = (cq.Workplane("XY")
          .circle(0.046875 / 2).extrude(0.023438)
          )

# Position the holes in a triangular formation within the rectangle
hole1 = holes.translate((0.242188, 0.039062, 0))
hole2 = holes.translate((1.5 - 0.242228 - 0.046875/ 2, 0.40625 - 0.039062 - 0.046875/2, 0))
hole3 = holes.translate((1.5 - 0.242228 - 0.046875 / 2, 0.039062 + 0.046875 / 2, 0))

# Subtract the holes from the rectangle
result = result - hole1 - hole2 - hole3

# Translate the entire part so that the base of the rectangle aligns with the origin in the Z-axis
result = result.translate((0, 0, 0.023438 / 2))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")