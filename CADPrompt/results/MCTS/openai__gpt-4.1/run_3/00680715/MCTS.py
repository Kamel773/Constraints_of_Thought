import cadquery as cq

# Parameters
d_outer = 1.5  # Outer diameter
thickness = 0.203459  # Wall thickness (to subtract twice)
d_inner = d_outer - 2 * thickness  # Inner diameter (central hole)
height = 0.00656  # Ring height

# Step 1: Sketch two concentric circles on XY-plane for the ring profile
ring = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)
)

# Step 3: Extrude the ring shape along the x-axis by the required distance (assuming 'required distance' means the ring's height, so the profile is swept along X by 'height')
# As the step is ambiguous, we'll interpret this as translating the ring so that its center is aligned to the midpoint of its height along X (not Z), i.e., move the ring along X by height/2
# If actual extrusion along X is required, replace the following translate with a sweep/extrude along X
ring = ring.translate((height / 2, 0, 0))

# Export to STL
ring.val().exportStl("MCTS.stl")