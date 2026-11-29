import cadquery as cq

# Parameters
diameter_cylinder = 0.988192
height_cylinder = 0.75
diameter_octagon = 0.79436
num_sides = 8

# Create the main cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(diameter_cylinder / 2)
    .extrude(height_cylinder)
)

# Create the octagonal hole as a regular polygon inscribed in a circle of the given diameter
oct_hole = (
    cq.Workplane("XY")
    .polygon(num_sides, diameter_octagon)
    .extrude(height_cylinder)
)

# Subtract the octagonal hole from the cylinder
result = cylinder.cut(oct_hole)

# Export the result as STL
result.val().exportStl("CoT.stl")