from cadquery import cq

cq = cq
# Create a sketch of a rectangle
rect = cq.Workplane("XY").rect(0.75, 0.664347).extrude(0.664347)
# Create a sketch of a right trapezoid
trap = cq.Workplane("XY").moveTo(0, 0).line(0.280836, 0).line(0, 0.374227).line(0.281837, 0).close().extrude(0.664347)
# Attach the longer base of the trapezoid to one end of the rectangle
combined = rect.union(trap.translate((0.75 - 0.562673, 0)))
# Save the output as an STL file
tiered_object = combined
# Save the output as an STL file
tiered_object.val().exportStl("CoT_RS.stl")