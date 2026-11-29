import cadquery as cq

# Parameters
d_outer = 1.5
thickness = 0.013033 * 2  # Subtract from both sides
d_inner = d_outer - thickness
height = 0.26068

# Create the ring (cylinder with a hole)
ring = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height, dir=(0,1,0))
)

# Export as STL
ring.val().exportStl("ToT.stl")