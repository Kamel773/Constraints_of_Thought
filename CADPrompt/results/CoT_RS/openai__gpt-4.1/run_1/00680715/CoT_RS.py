import cadquery as cq

# Parameters
d_outer = 1.5  # outer diameter
height = 0.00656
wall = 0.203459

d_inner = d_outer - 2 * wall  # central hole diameter

# Create the ring in the YZ plane (so we can extrude along X later)
ring = (
    cq.Workplane('YZ')
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height, both=False)
)

# Move the ring so its center aligns with the midpoint of its height (in the X direction)
ring = ring.translate((height/2, 0, 0))

# Export as STL
ring.val().exportStl("CoT_RS.stl")
