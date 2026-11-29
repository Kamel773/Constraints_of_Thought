import cadquery as cq

# Parameters
cylinder_diameter = 1.5
cylinder_height = 0.113636
hole_diameter = 0.738636

# Step 1: Draw base circle
cylinder = (
    cq.Workplane("XY")
    .circle(cylinder_diameter / 2)
    # Step 2: Extrude to cylinder height
    .extrude(cylinder_height)
)

# Step 3 & 4: Cut concentric through hole
result = (
    cylinder
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter, depth=cylinder_height)
)

# Export the result
result.val().exportStl("Const.stl")