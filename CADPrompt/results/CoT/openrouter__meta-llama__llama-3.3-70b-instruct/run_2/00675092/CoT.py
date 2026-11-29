from cadquery import cq

# Create a right triangular prism
result = (cq.Workplane("ZX")
           .moveTo(0, 0)
           .lineTo(0.75, 0)
           .lineTo(0, 0.75)
           .close()
           .extrude(-0.03)
           .translate((0, 0.375, 0)))

# Save the result as an STL file
result.val().exportStl("CoT.stl")