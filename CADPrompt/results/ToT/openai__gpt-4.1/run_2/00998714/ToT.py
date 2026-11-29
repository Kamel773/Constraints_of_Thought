import cadquery as cq
import math

# Dimensions
side = 0.929516
extrude_height = 0.3
diameter = 2/3 * side  # 0.619677
radius = diameter / 2

# Calculate triangle vertices (equilateral, pointing down)
h = math.sqrt(3)/2 * side
# Place the base centered on X axis, base at y=0, tip at negative y
v1 = (-side/2, 0)
v2 = (side/2, 0)
v3 = (0, -h)

# The semicircle cutout is at the bottom vertex (v3), centered there, protruding upwards
# The arc should be tangent to the triangle sides at the base.

# Create the triangle sketch
sketch = (
    cq.Sketch()
    .polygon([v1, v2, v3])
)

# Add the semicircle cutout at v3
# The center of the semicircle is at v3, but we want the flat side upwards (so the arc is at the bottom)
sketch = (
    sketch
    .vertices(v3)
    .circle(radius, mode="s") # This adds a circle, but we want only the top half (semicircle)
)

# To cut a semicircle: create a rectangle above the center, combine with the circle, then cut from the triangle
# So, we create a shape for the semicircle - a half-disc at v3
cutout = (
    cq.Workplane("XY")
    .moveTo(v3[0], v3[1])
    .center(0, 0)
    .threePointArc((radius, 0), (0, radius))
    .lineTo(0, 0)
    .close()
)

# Now, make the triangle, extrude, and cut out the semicircle
triangle = (
    cq.Workplane("XY")
    .polyline([v1, v2, v3, v1])
    .close()
    .extrude(extrude_height)
)

# Make the semicircle as a solid, extruded slightly more than the triangle, then cut
semicircle = (
    cq.Workplane("XY")
    .moveTo(v3[0], v3[1])
    .threePointArc((v3[0] + radius, v3[1]), (v3[0], v3[1] + radius))
    .lineTo(v3[0], v3[1])
    .close()
    .extrude(extrude_height + 0.01)
)

result = triangle.cut(semicircle)

# Export to STL
result.val().exportStl("ToT.stl")