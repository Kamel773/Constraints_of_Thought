import cadquery as cq

# Parameters
outer_diameter = 0.988192
height = 0.75
octagon_diameter = 0.79436
num_sides = 8

# Step 1: Create a circle sketch for the cylinder base
cylinder_base = cq.Workplane("XY").circle(outer_diameter / 2)

# Step 2: Extrude the circle to form the cylinder
cylinder = cylinder_base.extrude(height)

# Step 3: Cut the octagonal hole through the entire height, centered
# The octagon is inscribed in a circle of diameter octagon_diameter
result = (
    cylinder.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .polygon(num_sides, octagon_diameter / 2)
    .cutBlind(-height)
)

# Export as STL
result.val().exportStl("Const.stl")