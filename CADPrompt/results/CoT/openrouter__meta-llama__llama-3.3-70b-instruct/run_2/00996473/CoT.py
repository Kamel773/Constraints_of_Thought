from cadquery import cq

# Create a rectangle with specific dimensions and extrude it to a height
result = (cq.Workplane("XY")
           .rect(1.5, 0.40625)
           .extrude(0.023438)
           )

# Create three small cylindrical holes
hole1 = (cq.Workplane("XY")
          .moveTo(0.242188, 0.039062)
          .circle(0.046875 /2)
          .extrude(-0.023438)
          )

hole2 = (cq.Workplane("XY")
          .moveTo(1.5 - 0.242228 - 0.046875 / 2, 0.039062)
          .circle(0.046875 /2)
          .extrude(-0.023438)
          )

hole3 = (cq.Workplane("XY")
          .moveTo(1.5 - 0.242228 - 0.046875/ 2, 0.40625 - 0.039062 - 0.046875 /2)
          .circle(0.046875 /2)
          .extrude(-0.023438)
          )

# Cut the holes from the rectangle
result = result.cut(hole1)
result = result.cut(hole2)
result = result.cut(hole3)

# Translate the entire part so that the base of the rectangle aligns with the origin in the Z-axis
result = result.translate((0, 0, 0.023438 / 2))

# Save the result as an STL file
result.val().exportStl("CoT.stl")