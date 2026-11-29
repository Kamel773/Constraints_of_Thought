import cadquery as cq

# Parameters
d_outer = 1.5  # Outer diameter
height = 0.00656  # Height of the ring
wall_thickness = 0.203459  # Thickness to subtract on each side
d_inner = d_outer - 2 * wall_thickness  # Inner diameter

# Create the ring profile in the YZ plane (so we can extrude along X)
ring_profile = (
    cq.Workplane("YZ")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height, both=False, combine=True)
)

# Move the ring so its center is at (height/2, 0, 0) (midpoint of height on X-axis)
ring_aligned = ring_profile.translate((height / 2, 0, 0))

# Export to STL
ring_aligned.val().exportStl("ToT.stl")