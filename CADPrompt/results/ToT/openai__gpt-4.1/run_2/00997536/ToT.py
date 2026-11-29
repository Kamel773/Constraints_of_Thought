import cadquery as cq

# Cylinder parameters
diameter_cyl = 0.988192
height_cyl = 0.75

# Octagon (hole) parameters
diameter_oct = 0.79436  # distance between parallel sides (across flats)
sides_oct = 8

# Create the main cylinder
cyl = (
    cq.Workplane("XY")
    .circle(diameter_cyl / 2)
    .extrude(height_cyl)
)

# Create the octagon profile
import math
def regular_polygon_points(sides, flat_diameter):
    # Calculate circumradius from flat-to-flat diameter
    angle = math.pi / sides
    r = flat_diameter / (2 * math.cos(angle))
    points = []
    for i in range(sides):
        theta = 2 * math.pi * i / sides
        x = r * math.cos(theta)
        y = r * math.sin(theta)
        points.append((x, y))
    return points

oct_pts = regular_polygon_points(sides_oct, diameter_oct)

# Cut the octagon hole
result = (
    cyl
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .polyline(oct_pts)
    .close()
    .cutBlind(-height_cyl)
)

# Export to STL
result.val().exportStl("ToT.stl")