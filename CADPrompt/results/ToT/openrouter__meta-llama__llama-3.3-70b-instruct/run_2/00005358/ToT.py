from cadquery import cq

cq = cq
# Create a workplane to build the ring
ring = (cq.Workplane("XY").circle(0.75).extrude(0.01463)
       - cq.Workplane("XY").circle(0.72616).extrude(0.01463))
# Save the ring as an STL file
ring.val().exportStl("ToT.stl")