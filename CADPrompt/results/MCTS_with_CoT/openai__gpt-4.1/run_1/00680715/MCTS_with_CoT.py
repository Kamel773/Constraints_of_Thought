import cadquery as cq

outer_diameter = 1.5
height = 0.00656
thickness = 0.203459
inner_diameter = outer_diameter - 2 * thickness

# Step 1 & 2: Create outer and inner circles on XY plane (ring profile)
ring_sketch = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
)

# Step 3: Extrude to height along Z
ring = ring_sketch.extrude(height)

# Step 4: Translate so center of ring aligns with midpoint of its height along x-axis
# That is, move so the center of the ring is at x = height/2
ring = ring.translate((height / 2, 0, 0))

ring.val().exportStl("MCTS_with_CoT.stl")