import cadquery as cq
import math

# Triangle parameters
side = 0.929516
height = math.sqrt(side**2 - (side/2)**2)  # Height of equilateral triangle

# Semicircle parameters
diam = 2/3 * side  # ~0.619677
radius = diam/2

# Triangle points, pointing downwards, base at y = 0, apex at negative y
# Place base from (-side/2, 0) to (side/2, 0), apex at (0, -height)
p1 = (-side/2, 0)
p2 = (side/2, 0)
p3 = (0, -height)

# Semicircle: center at midpoint of base, at (0,0), cut downward
# We'll draw the triangle, then subtract the semicircle

result = (
    cq.Workplane("XY")
    .polyline([p1, p2, p3, p1])
    .close()
    .extrude(0.3)
    .faces("<Z")  # Bottom face
    .workplane(centerOption="CenterOfBoundBox")
    .center(0,0)
    .circle(radius)
    .cutThruAll()
)

result.val().exportStl("ToT.stl")