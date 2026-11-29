import cadquery as cq

# Define dimensions
length = 0.725228
height = 0.103604
quarter = length / 4
half = length / 2
extra = 0.0155

# Define the seven vertices for the pentagon-like shape
pts = [
    (0, 0),
    (length, 0),
    (0.932436, quarter + extra),
    (1.05676, half),
    (0.932436, length - (quarter + extra)),
    (length, length),
    (0, length)
]

# Create 2D closed polyline sketch
wp = cq.Workplane("XY").polyline(pts).close()

# Extrude the sketch
solid = wp.extrude(height)

# Translate so base aligns with XY and lower-left corner at origin
# The base is already at Z=0, and lower-left corner at (0,0,0), so no translation needed
# (If not, would use .translate((dx, dy, dz)))

# Export the final solid
solid.val().exportStl("MCTS_with_CoT.stl")