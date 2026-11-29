import cadquery as cq

# Define parameters
outer_diameter = 1.5
reduction = 0.013033
inner_diameter = outer_diameter - 2 * reduction  # 1.473934
height = 0.26068

# 1. Sketch two concentric circles on the XY plane
ring_sketch = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
)

# 2. Extrude the ring sketch along the positive Z-axis by height
ring = ring_sketch.extrude(height)

# 3. Export to STL
ring.val().exportStl("MCTS.stl")