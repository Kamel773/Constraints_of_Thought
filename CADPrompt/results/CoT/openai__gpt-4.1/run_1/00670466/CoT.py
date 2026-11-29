import cadquery as cq
import math

# Triangle parameters
base = 0.150756  # length of base
height = 1.5     # height from base to apex
extrude_height = 0.188445  # extrusion thickness

# The base is along the X axis, centered at origin
p1 = (-base/2, 0)
p2 = (base/2, 0)
p3 = (0, height)

# Create the isosceles triangle sketch
triangle = (
    cq.Workplane('XY')
    .polyline([p1, p2, p3, p1])
    .close()
)

# Extrude to create 3D object
tri_obj = triangle.extrude(extrude_height)

# Export as STL
tri_obj.val().exportStl("CoT.stl")