from cadquery import cq

# Step 1: Draw a circle with a specified diameter
radius = 0.95 / 2
workplane = cq.Workplane("XY").circle(radius)

# Step 2: Extrude the circle to form a cylinder with a specified height
cylinder = workplane.extrude(0.475)

# Step 3: Calculate the width of the rectangle based on the circle's diameter
rectangle_width = 0.95 * (4 / 5)

# Step 4: Define the rectangle's dimensions and position on the cylinder's top surface
rectangle_length = 0.7
rectangle_height = 0.0275
rectangle = (
    cq.Workplane("XY")
    .rect(rectangle_width, rectangle_length, centered=True)
    .extrude(rectangle_height)
)

# Position the rectangle on the top surface of the cylinder
assembly = cylinder.union(rectangle.translate((0, 0, 0.475 - rectangle_height)))

# Step 5: Extrude the rectangle to a specified height to complete the 3D model
extrusion_height = 0.2375
final_model = assembly.union(
    rectangle.translate((0, 0, 0.475 - rectangle_height)).extrude(extrusion_height)
)

# Save the output with .val().exportStl("Const.stl")
final_model.val().exportStl("Const.stl")