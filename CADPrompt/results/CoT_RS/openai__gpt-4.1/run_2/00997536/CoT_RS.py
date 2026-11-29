import cadquery as cq
import math

# Parameters
diameter_cylinder = 0.988192
height_cylinder = 0.75
diameter_octagon = 0.79436  # Distance across flats
num_sides = 8

# Create the outer cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(diameter_cylinder / 2)
    .extrude(height_cylinder)
)

# The polygon() method uses circumradius (distance from center to vertex).
# circumradius = (across_flats) / (2 * cos(pi/8))
circumradius = (diameter_octagon / 2) / math.cos(math.pi / num_sides)

cylinder_with_hole = (
    cylinder
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .polygon(num_sides, circumradius)
    .cutThruAll()
)

# Export as STL
cylinder_with_hole.val().exportStl("CoT_RS.stl")
