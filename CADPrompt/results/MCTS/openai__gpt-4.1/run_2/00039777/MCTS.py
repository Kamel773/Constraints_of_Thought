import cadquery as cq

# Define the pentagon-like shape's vertices
length = 0.725228
height = 0.103604
# Precompute repeated values for better readability
v3_y = length / 4 + 0.0155
v5_y = length - v3_y

vertices = [
    (0, 0),
    (length, 0),
    (0.932436, v3_y),
    (1.05676, length / 2),
    (0.932436, v5_y),
    (length, length),
    (0, length)
]

# Create the sketch by connecting the vertices
pentagon_sketch = (
    cq.Workplane('XY')
    .polyline(vertices)
    .close()
)

# Extrude the sketch
pentagon_solid = pentagon_sketch.extrude(height)

# Translate so the base aligns with Z=0 (if not already)
# Since we extrude upwards from XY, the base is already at Z=0
# But if needed for clarity, apply a translate of (0, 0, 0)
pentagon_solid = pentagon_solid.translate((0, 0, 0))

# Export to STL
pentagon_solid.val().exportStl("MCTS.stl")