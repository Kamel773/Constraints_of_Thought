import cadquery as cq

# Parameters
d_outer = 1.5
height = 0.01463
d_inner = 1.45232

# Create the ring as a hollow cylinder
ring = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)
)

# Export as STL
ring.val().exportStl("CoT.stl")