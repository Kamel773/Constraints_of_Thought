from cadquery import cq

# Create a rectangular prism
result = (cq.Workplane("XY")
          .rect(1.5, 1.02857)
          .extrude(0.17143)
           )

# Create four small holes within the top face of the rectangle
holes = (cq.Workplane("XY")
          .moveTo(0.263507, 0.219429)
          .circle(0.095635 / 2).extrude(0.17143)
          .moveTo(1.5 - 0.263507, 0.219429)
          .circle(0.095635 / 2).extrude(0.17143)
          .moveTo(0.263507, 1.02857 - 0.219429)
          .circle(0.095635 / 2).extrude(0.17143)
          .moveTo(1.5 - 0.263507, 1.02857 - 0.219429)
          .circle(0.095635 / 2).extrude(0.17143)
           )

# Combine the rectangular prism and the holes
result = result.cut(holes)
result.val().exportStl("CoT.stl")