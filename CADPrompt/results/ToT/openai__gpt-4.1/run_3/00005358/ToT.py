import cadquery as cq

# Parameters
d_outer = 1.5  # outer diameter
height = 0.01463  # height
d_inner = 1.45232  # inner diameter

# Create outer cylinder
ring = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)
)

# Export to STL
ring.val().exportStl("ToT.stl")