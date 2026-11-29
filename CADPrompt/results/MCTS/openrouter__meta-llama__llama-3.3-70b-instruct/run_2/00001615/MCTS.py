from cadquery import cq

# Create a cylinder with a height of 1.5 units and a diameter of 0.6 units
result = (cq.Workplane("XY")
           .circle(0.3)
           .extrude(1.5))

# Create a rectangular prism with the specified dimensions
rect_prism = (cq.Workplane("XY")
               .rect(0.6, 0.235)
               .extrude(0.292))

# Position the rectangular prism at the top center of the cylinder
rect_prism = rect_prism.translate((0, 0, 1.5 - 0.292))

# Cut the positioned rectangular prism out of the top of the cylinder
result = result.cut(rect_prism)

# Export the resulting cylinder with the cutout portion as an STL file
result.val().exportStl("MCTS.stl")