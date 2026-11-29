import cadquery as cq

# Parameters
outer_diameter = 0.988192  # Cylinder diameter
height = 0.75              # Cylinder height
octagon_diameter = 0.79436 # Octagon circumscribed diameter
num_sides = 8              # Octagon sides

# 1. Create a 2D sketch of a circle for the main cylinder base
cylinder = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(height)
)

# 2 & 3. Create a sketch of the octagon on the top face, centered
# CadQuery's polygon uses 'circumradius' as the distance from center to a vertex in v2,
# and 'radius' in v1, but the parameter name is 'radius' for CadQuery 2.x.
polygon_radius = octagon_diameter / 2

octagon_hole = (
    cq.Workplane("XY")
    .polygon(num_sides, polygon_radius)  # correct: first argument is nSides, second is radius
    .extrude(height)
)

# 5. Cut the octagonal profile through the entire height of the cylinder
result = cylinder.cut(octagon_hole)

# Export the result as STL
result.val().exportStl("Const.stl")