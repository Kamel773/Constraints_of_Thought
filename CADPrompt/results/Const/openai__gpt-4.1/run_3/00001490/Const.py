import cadquery as cq

# Parameters
cylinder_radius = 0.75
cylinder_height = 0.48649
hole_diameter = 0.243243243243244
hole_radius = hole_diameter / 2

# Step 1: Create the main cylinder
result = (
    cq.Workplane("XY")
    .circle(cylinder_radius)
    .extrude(cylinder_height)
)

# Step 2 & 3: Make a central hole through the entire cylinder height
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .hole(hole_diameter, depth=cylinder_height)
)

# Export the result
result.val().exportStl("Const.stl")