import cadquery as cq

# Parameters
d_outer = 1.5
thickness = 0.203459
height = 0.00656

d_inner = d_outer - 2 * thickness

# 1. Sketch two concentric circles (ring) on the XY plane
ring_sketch = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
)

# 2. Extrude the ring sketch to the specified height
ring = ring_sketch.extrude(height)

# 3. Extrude the ring solid along the x-axis to form a 3D body
# We'll interpret this as translating (moving) the ring along the x-axis so its center aligns with the midpoint of its height.
# Since the ring is centered at (0,0, height/2) after extrusion, move it so that the center is at (height/2, 0, 0)
# i.e., move by (height/2, 0, -height/2)
ring = ring.translate((height/2, 0, -height/2))

# Export as STL
ring.val().exportStl("MCTS.stl")