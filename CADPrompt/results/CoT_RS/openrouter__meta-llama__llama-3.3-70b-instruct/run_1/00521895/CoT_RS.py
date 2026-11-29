from cadquery import cq

# Create a rectangular prism
rect_prism = (cq.Workplane("XY")
              .rect(1, 0.75)
              .extrude(0.75))

# Create a hollow cylinder
hollow_cylinder = (cq.Workplane("XY")
                   .circle(0.25)
                   .extrude(0.75)
                   .faces("<Z")
                   .fillet(0.05))

# Subtract the cylinder from the prism to create a hole
result = rect_prism - hollow_cylinder

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")