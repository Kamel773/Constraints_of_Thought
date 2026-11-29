import cadquery as cq

# Parameters
rect_length = 0.848067
rect_width = 0.197368
circle1_diam = 0.157782  # Smaller end
circle2_diam = 0.196626  # Larger end
thickness = 0.04         # Extrusion thickness (arbitrary, but reasonable for a wrench)
hole_diam = 0.094737

# Calculate positions for ends
half_length = rect_length / 2

# Start a 2D sketch
sketch = (
    cq.Workplane("XY")
    # Draw the central rectangle
    .rect(rect_length, rect_width)
    # Draw circles at each end
    .circle(circle1_diam / 2).translate((-half_length, 0))
    .rect(rect_length, rect_width)
    .circle(circle2_diam / 2).translate((half_length, 0))
    # Union is not needed, the objects will be fused upon extrusion
)

# Instead, use union after making solids, or better: combine with wire method.
# Here is a robust way:
simple_sketch = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .pushPoints([(-half_length, 0), (half_length, 0)])
    .circle(circle1_diam / 2)
    .circle(circle2_diam / 2)
)

# Extrude to get the 3D wrench shape
wrench = simple_sketch.extrude(thickness)

# Cut holes in both ends
wrench = (
    wrench.faces('>Z').workplane(centerOption='CenterOfMass')
    .pushPoints([(-half_length, 0), (half_length, 0)])
    .hole(hole_diam)
)

# Export to STL
wrench.val().exportStl("MCTS.stl")