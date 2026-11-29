import cadquery as cq
import math

# Parameters
side = 0.929516
height = 0.3
diam = 0.619677
radius = diam / 2.0

# Calculate triangle vertices for equilateral triangle pointing down
tri_h = (math.sqrt(3)/2) * side
v0 = (0, -tri_h/3)                     # bottom vertex
v1 = (-side/2, tri_h*2/3)              # top left
v2 = (side/2, tri_h*2/3)               # top right

# Draw the triangle
triangle = (
    cq.Workplane("XY")
    .moveTo(*v0)
    .lineTo(*v1)
    .lineTo(*v2)
    .close()
)

# Add semicircular cut at bottom vertex, diameter = 2/3 of side
# Semicircle is cut out from the bottom corner (v0), opening downward

# Create the triangle face for sketching the semicircle
sketch = (
    cq.Workplane("XY")
    .moveTo(*v0)
    .lineTo(*v1)
    .lineTo(*v2)
    .close()
)

# Add the semicircle to the bottom vertex (v0), opening downward
semicircle_y = v0[1] - radius  # center of semicircle below v0
sketch = (
    sketch
    .moveTo(v0[0] - radius, v0[1])
    .threePointArc((v0[0], semicircle_y), (v0[0] + radius, v0[1]))
    .close()
)

# Extrude the profile
result = sketch.extrude(height)

result.val().exportStl("MCTS_with_Const.stl")
