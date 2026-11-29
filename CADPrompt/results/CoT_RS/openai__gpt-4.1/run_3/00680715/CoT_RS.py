import cadquery as cq

# Parameters
d_outer = 1.5  # outer diameter
thickness = 0.203459  # thickness to subtract from each side
height = 0.00656  # height along z-axis

# Compute inner diameter
d_inner = d_outer - 2 * thickness

# Create the ring (cylinder with a hole)
ring = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)
)

# Move the ring so the center aligns with the midpoint of its height (centered on height)
ring = ring.translate((0, 0, -height / 2))

# Extrude the ring along the x-axis by moving it so its axis is along x (rotate from Z to X)
ring = ring.rotate((0, 0, 0), (0, 1, 0), 90)

# Export as STL
ring.val().exportStl("CoT_RS.stl")