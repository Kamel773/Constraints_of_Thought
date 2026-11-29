import cadquery as cq

# Parameters
cylinder_diameter = 0.95
cylinder_radius = cylinder_diameter / 2
cylinder_height = 0.475

rectangle_width = 0.76  # approx 4/5 of the diameter
rectangle_length = 0.7
rectangle_thickness = 0.0275  # about 1/10 of the width
rectangle_extrude_height = 0.2375  # about half the cylinder height

# Step 1: Draw base circle
result = (
    cq.Workplane("XY")
    .circle(cylinder_radius)
)

# Step 2: Extrude to form cylinder
result = result.extrude(cylinder_height)

# Step 3: On the top face, center a rectangle
top_face = result.faces("+Z").workplane(centerOption="CenterOfMass")

# Step 4 & 5: Draw and extrude the rectangle vertically
result = (
    top_face
    .rect(rectangle_width, rectangle_length, forConstruction=False)
    .extrude(rectangle_extrude_height)
    .union(result)
)

# Export the final solid
result.val().exportStl("Const.stl")