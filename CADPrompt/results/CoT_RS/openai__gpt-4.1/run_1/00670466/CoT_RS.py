import cadquery as cq
import math

# Parameters
t_base = 0.150756  # base length of triangle
height = 1.5       # height from base to top vertex
extrude_height = 0.188445

# The base is along the x-axis, centered at the origin for symmetry
# Two base angles close to 90 deg => top angle close to 0 deg
# Let's put base points at (-t_base/2, 0) and (t_base/2, 0), apex at (0, height)

triangle_points = [
    (-t_base/2, 0),
    (t_base/2, 0),
    (0, height)
]

result = (
    cq.Workplane("XY")
    .polyline(triangle_points)
    .close()
    .extrude(extrude_height)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")