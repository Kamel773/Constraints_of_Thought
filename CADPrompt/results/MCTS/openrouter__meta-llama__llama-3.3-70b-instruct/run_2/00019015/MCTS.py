from cadquery import cq

# Create a cylinder with a height of 0.468766 units and a diameter of 1.31858 units
result = (cq.Workplane("XY")
           .circle(1.31858 / 2)
           .extrude(0.468766)
           )

# Create a rectangular prism with a length of 1.5 units, a width of 0.1875 units, and a height of 0.075 units
prism = (cq.Workplane("XY")
          .rect(1.5, 0.1875)
          .extrude(0.075)
          )

# Position the rectangular prism horizontally on top of the cylinder, aligning its center with the center of the cylinder
combined = result.union(prism.translate((0, 0, 0.468766)))

# Save the output as an STL file
combined.val().exportStl("MCTS.stl")