from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("ZX").lineTo(0.75, 0).lineTo(0, 0.75).close().extrude(-0.03).translate((0, 0, 0))

# Save the result to an STL file
result.val().exportStl("ToT.stl")