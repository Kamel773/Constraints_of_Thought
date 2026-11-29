import cadquery as cq

# Parameters
d_outer = 1.5
height = 0.26068
hole_offset = 0.013033

d_inner = d_outer - 2 * hole_offset

# Create ring, extrude along y-axis (which is (0,1,0))
ring = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height, dir=(0,1,0))
)

# Export STL
ring.val().exportStl("ToT.stl")