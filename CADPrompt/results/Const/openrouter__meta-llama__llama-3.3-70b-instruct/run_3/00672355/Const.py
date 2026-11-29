from cadquery import cq

# Step 1: Create a circle with a specified diameter
circle = cq.Workplane("XY").circle(0.95 / 2)

# Step 2: Extrude the circle to form a cylinder with a specified height
cylinder = circle.extrude(0.475)

# Step 3: Calculate the width of the rectangle based on the circle's diameter
rectangle_width = 0.95 * (4/5)

# Step 4: Define the rectangle's dimensions and position on the cylinder's top surface
rectangle = (
    cq.Workplane("XY")
    .rect(rectangle_width, 0.7, centered=True)
    .extrude(0.0275)
)

# Step 5: Extrude the rectangle to a specified height to complete the 3D model
extrusion = (
    cq.Workplane("XY")
    .rect(rectangle_width, 0.7, centered=True)
    .extrude(0.2375)
)

# Combine the cylinder and extrusion
result = cylinder.union(extrusion)

# Export the result as an STL file
result.val().exportStl("Const.stl")