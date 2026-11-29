from cadquery import cq
# Create a workplane
wp = cq.Workplane("XY")
# Create the ring
ring = (wp.circle(0.75).extrude(0.01463) - wp.circle(0.72616).extrude(0.01463))
# Export to STL file
ring.val().exportStl("ToT.stl")