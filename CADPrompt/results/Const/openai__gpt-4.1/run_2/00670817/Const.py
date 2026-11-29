import cadquery as cq

# Step 1: Draw a circle with diameter 1.5 units at the origin
base_diameter = 1.5
cylinder_height = 0.113636
hole_diameter = 0.738636

# Create the base circle and extrude to form the solid cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(base_diameter / 2)
    .extrude(cylinder_height)
)

# Step 3: Draw a circle for the hole on the center of the top face
# Step 4: Cut the through-hole
cylinder_with_hole = (
    cylinder
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter, depth=cylinder_height)
)

# Export the final solid
cylinder_with_hole.val().exportStl("Const.stl")