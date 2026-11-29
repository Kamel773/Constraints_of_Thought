import cadquery as cq

# Parameters
outer_diameter = 1.5
outer_radius = outer_diameter / 2.0
height = 0.381001
hole_diameter = 0.060198
hole_radius = hole_diameter / 2.0

# Step 1: Draw the outer circle (base of cylinder)
part = (
    cq.Workplane("XY")
    .circle(outer_radius)
)

# Step 2: Extrude the outer circle positively to create the solid cylinder
part = part.extrude(height)

# Step 3: Draw the inner circle at the center (for the hole)
# Step 4: Negatively extrude the inner circle through the entire cylinder to make the hole
part = (
    part.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .circle(hole_radius)
    .cutBlind(-height)
)

# Export the resulting solid as STL
part.val().exportStl("Const.stl")