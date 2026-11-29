import cadquery as cq
# Trapezium (trapezoid) parameters
base_length = 0.495408
Top_length = 0.148743
height = 0.233091
width = 0.744939
# Centered on XY, base at -height/2, top at +height/2
dx = (base_length - Top_length) / 2
# Define 2D points for the trapezium
points = [
    (-base_length/2, -height/2),
    (base_length/2, -height/2),
    (Top_length/2, height/2),
    (-Top_length/2, height/2)
]
# Create the 2D sketch
sketch = cq.Workplane("XY").polyline(points).close()
# Extrude symmetrically along Z
result = sketch.extrude(width, both=True)
# Ensure centered at origin (already is by construction)
result.val().exportStl("MCTS_with_CoT.stl")