import cadquery as cq

# Parameters
outer_diameter = 1.5
thickness = 0.013033
inner_diameter = outer_diameter - 2 * thickness
height = 0.26068

# 1. Sketch two concentric circles on the XY plane
ring_sketch = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
)

# 2. Extrude the ring along the Z-axis to the specified height
# extrude() expects a scalar (length), not a direction vector
ring = ring_sketch.extrude(height)

# 3. Position the ring so that its base is centered at the origin on the XY plane
# Extrusion is along +Z, so translate in -Z by half the height to center about the Z axis.
ring = ring.translate((0, 0, -height/2))

# Export as STL
ring.val().exportStl("MCTS.stl")