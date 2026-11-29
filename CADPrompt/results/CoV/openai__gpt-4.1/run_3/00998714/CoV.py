import cadquery as cq
import math

# Parameters
side = 0.929516
height = side * math.sqrt(3) / 2
semicircle_diam = 0.619677
semicircle_rad = semicircle_diam / 2

# Triangle points
p1 = (-side/2, 0)
p2 = (side/2, 0)
p3 = (0, -height)

# Create triangle profile
wp = cq.Workplane('XY')
triangle = wp.polyline([p1, p2, p3, p1]).close()

# Cut semicircle from triangle base (at p3, facing down)
triangle = triangle.center(p3[0], p3[1])
triangle = triangle.moveTo(-semicircle_rad, 0)
triangle = triangle.threePointArc((0, -semicircle_rad), (semicircle_rad, 0))
triangle = triangle.lineTo(0, 0).close()
# Move profile back to origin (undo center)
triangle = triangle.center(-p3[0], -p3[1])

# Extrude
result = triangle.extrude(0.3)

# Export STL
result.val().exportStl("CoV.stl")