import cadquery as cq

# Parameters
cylinder_diameter = 0.988192
cylinder_height = 0.75
octagon_diameter = 0.79436
num_sides = 8

# Step 1: Create a circular sketch for the cylinder's base
cylinder = (
    cq.Workplane("XY")
    .circle(cylinder_diameter / 2)
)

# Step 2: Extrude the circular sketch to form the cylinder
cylinder = cylinder.extrude(cylinder_height)

# Step 3: Create a regular octagonal sketch for the hole on the top face
octagon = (
    cq.Workplane("XY")
    .polygon(num_sides, octagon_diameter)
)

# Step 4: Cut-extrude the octagonal sketch through the cylinder to make the hole
# Align the octagon with the cylinder axis and cut through the full height
result = (
    cylinder.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .polygon(num_sides, octagon_diameter)
    .cutBlind(-cylinder_height)
)

# Export the result as STL
result.val().exportStl("Const.stl")