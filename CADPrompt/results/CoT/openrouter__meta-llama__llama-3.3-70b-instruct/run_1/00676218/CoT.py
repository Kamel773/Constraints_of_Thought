from cadquery import cq

cq.Workplane
# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.5, 1.5).extrude(0.023438)

# Create the first square and extrude it
result = result.union(cq.Workplane("XY").rect(1.5 - 0.05625 * 2, 1.5 - 0.05625 * 2).extrude(0.023438).translate((0, 0, 0.023438)))

# Save the result to an STL file
result.val().exportStl("CoT.stl")