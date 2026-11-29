from cadquery import cq

cq = cq
# Create a new CAD query workspace
workplane = cq.Workplane("XY").circle(0.75).extrude(0.09494)
# Create the outer cylinder
result = workplane.cut(cq.Workplane("XY").circle(0.46519).extrude(0.09494))
# Create the central hole
result.val().exportStl("ToT.stl")
# Export the result as an STL file