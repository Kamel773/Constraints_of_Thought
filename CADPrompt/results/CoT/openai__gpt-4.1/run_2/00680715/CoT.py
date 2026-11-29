import cadquery as cq

# Parameters
d_outer = 1.5  # Outer diameter
ring_height = 0.00656  # Height of the ring
subtract_val = 0.203459

d_inner = d_outer - 2 * subtract_val  # Inner diameter

# Step 1: Create the ring as a cylinder with a hole (difference of two cylinders)
ring = (
    cq.Workplane('XY')
    .circle(d_outer / 2).circle(d_inner / 2).extrude(ring_height)
)

# Step 2: Extrude the ring along the x-axis (instead of z), so we need to rotate it
# The default extrusion is along Z, so rotate by 90 deg about Y to align height along X
ring = ring.rotate((0,0,0), (0,1,0), 90)

# Step 3: Position the ring so that its center is at the midpoint of its height along the x-axis
# After rotation, the height is along X, so translate by -ring_height/2 along X to center it
ring = ring.translate((-ring_height / 2, 0, 0))

# Step 4: Export
ring.val().exportStl("CoT.stl")