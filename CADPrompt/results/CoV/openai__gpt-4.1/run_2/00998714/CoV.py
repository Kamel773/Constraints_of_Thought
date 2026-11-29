import cadquery as cq
import math

side = 0.929516
h = math.sqrt(3)/2 * side
semicirc_diam = 2/3 * side
semicirc_radius = semicirc_diam / 2

# Vertices of the triangle
v0 = (0, 0)
v1 = (-side/2, h)
v2 = (side/2, h)

# Make solid triangle (closed wire, then face), then extrude
tri = cq.Workplane('XY').polyline([v0, v1, v2]).close().consolidateWires().faces().first().extrude(0.3)

# Semicircle: Draw arc centered at (0, semicirc_radius) above v0
arc_points = []
num_points = 32
for i in range(num_points + 1):
    angle = math.pi + (-math.pi) * i / num_points
    x = semicirc_radius * math.cos(angle)
    y = semicirc_radius + semicirc_radius * math.sin(angle)
    arc_points.append((x, y))
# Close base with straight line
arc_points.append((semicirc_radius, 0))
arc_points.append((-semicirc_radius, 0))

semicirc = cq.Workplane('XY').polyline(arc_points).close().consolidateWires().faces().first().extrude(0.3)

# Now cut the extruded semicircle from the extruded triangle
result = tri.cut(semicirc)

result.val().exportStl('CoV.stl')