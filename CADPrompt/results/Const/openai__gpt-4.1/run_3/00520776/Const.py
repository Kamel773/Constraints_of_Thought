import cadquery as cq

# Step 1: Draw the outer circle to define the base of the cylinder.
cylinder_diameter = 1.5
cylinder_radius = cylinder_diameter / 2
cylinder_height = 0.381001

result = (
    cq.Workplane("XY")
    .circle(cylinder_radius)
    # Step 2: Extrude the outer circle positively to form the main cylinder.
    .extrude(cylinder_height)
)

# Step 3: Draw a smaller circle at the center of the cylinder's top face to define the hole.
hole_diameter = 0.060198
hole_radius = hole_diameter / 2
hole_height = cylinder_height

# Step 4: Negatively extrude the inner circle through the entire height to create the vertical hole.
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(hole_radius)
    .cutBlind(-hole_height)
)

# Export the solid to STL
result.val().exportStl("Const.stl")