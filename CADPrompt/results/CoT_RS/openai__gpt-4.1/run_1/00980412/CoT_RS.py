import cadquery as cq

# Parameters
gap = 0.015  # Thickness of the hollow frame
base = 0.037173  # Base length of the right triangle
height = 0.759401  # Height of the right triangle
thickness = 0.015931  # Extrusion thickness

# Outer triangle points (right-angled at origin)
outer_pts = [
    (0, 0),
    (base, 0),
    (0, height),
    (0, 0)
]

# Inner triangle points (offset inwards by frame gap)
# To offset correctly, we need to move each side inward by 'gap'.
# For a right triangle at origin, the offset points are:
# (gap, gap), (base-gap, gap), (gap, height-gap)
inner_pts = [
    (gap, gap),
    (base - gap, gap),
    (gap, height - gap),
    (gap, gap)
]

# Create 2D triangular frame as a wire
sketch = (
    cq.Workplane("XY")
    .polyline(outer_pts).close()
    .polyline(inner_pts).close()
    .extrude(thickness)
)

# Save the resulting solid
sketch.val().exportStl("CoT_RS.stl")
