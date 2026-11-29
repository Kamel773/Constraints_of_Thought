from cadquery import cq

cq = cq
# Create a large cylinder
result = (cq.Workplane("XY")
           .circle(0.059646 / 2)
           .extrude(0.750036)
           # Create a smaller, longer cylinder on the bottom of the first cylinder
           .faces("<Z")
           .circle(0.029823)
           .extrude(-3.75018))

# Save the result to an STL file
result.val().exportStl("ToT.stl")