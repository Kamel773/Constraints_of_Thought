from cadquery import cq

# Create a rectangular prism
rect_prism = cq.Workplane('XY').rect(1, 0.75).extrude(0.75)

# Create a hollow cylinder
cylinder = (cq.Workplane('XY')
                .circle(0.25).extrude(0.75)
                .translate((0.5, 0.375, 0)))

# Subtract the cylinder from the rectangular prism
result = rect_prism - cylinder

# Save the result as an STL file
result.val().exportStl('CoT.stl')