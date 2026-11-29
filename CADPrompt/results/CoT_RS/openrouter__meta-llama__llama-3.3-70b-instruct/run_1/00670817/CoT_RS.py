from cadquery import cq

cq = cq
# Create a new workplane
workplane = cq.Workplane("XY").circle(0.75).extrude(0.113636)
# Create a cylinder with a circular hole
result = workplane.cut(cq.Workplane("XY").circle(0.369318).extrude(0.113636))
# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")