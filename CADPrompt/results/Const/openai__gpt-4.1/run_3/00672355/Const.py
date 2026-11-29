import cadquery as cq

# Parameters
cylinder_diameter = 0.95
cylinder_radius = cylinder_diameter / 2
cylinder_height = 0.475

rectangle_width = 0.76
rectangle_length = 0.7
rectangle_height = 0.0275  # Not used as a 3D extrusion, but for completeness
extrude_rectangle_height = 0.2375

# Step 1 & 2: Create the main cylinder
result = (
    cq.Workplane("XY")
    .circle(cylinder_radius)
    .extrude(cylinder_height)
)

# Step 3-6: Create the centered rectangle and extrude it upward from the top face
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(rectangle_width, rectangle_length, centered=True)
    .extrude(extrude_rectangle_height)
)

# Export the result as STL
result.val().exportStl("Const.stl")