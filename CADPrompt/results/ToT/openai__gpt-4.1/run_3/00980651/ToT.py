import cadquery as cq
import math

# Parameters
hex_side = 1.47802
hex_height = 0.5
cyl_diameter = 1.2
cyl_height = 0.25

# Create hexagon (centered at the origin)
hexagon = (
    cq.Workplane("XY")
    .polygon(6, 2*hex_side*math.sin(math.pi/6)) # polygon inscribed diameter
    .extrude(hex_height)
)

# Create cylinder (centered at the origin)
cylinder = (
    cq.Workplane("XY")
    .circle(cyl_diameter/2)
    .extrude(cyl_height)
)

# Position the cylinder on top of the hexagon
# The bottom of the cylinder coincides with the top of the hexagon
assembly = hexagon.union(cylinder.translate((0, 0, hex_height)))

# Export to STL
assembly.val().exportStl("ToT.stl")