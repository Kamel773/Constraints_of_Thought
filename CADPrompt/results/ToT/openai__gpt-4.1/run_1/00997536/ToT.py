import cadquery as cq

# Parameters
diameter = 0.988192
height = 0.75
oct_diameter = 0.79436
sides = 8

# Create the cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(diameter / 2)
    .extrude(height)
)

# Create the octagonal hole
cylinder_with_hole = (
    cylinder
    .faces(">Z").workplane(centerOption="CenterOfMass")
    .polygon(sides, oct_diameter)
    .cutBlind(-height)
)

# Export as STL
cylinder_with_hole.val().exportStl("ToT.stl")