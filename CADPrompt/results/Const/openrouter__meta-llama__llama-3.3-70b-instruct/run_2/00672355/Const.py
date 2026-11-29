from cadquery import cq

# Step 1: Draw a circle with a specified diameter
radius = 0.95 / 2

circle = cq.Workplane("XY").circle(radius)

# Step 2: Extrude the circle to form a cylinder with a specified height
cylinder = circle.extrude(0.475)

# Step 3 & 4: Calculate and define the rectangle's dimensions
rectangle_width = 0.95 * (4/5)
rectangle_length = 0.7
rectangle_height = 0.0275

# Step 5: Center the rectangle on the top surface of the cylinder
rectangle = (cq.Workplane("XY")
               .rect(rectangle_width, rectangle_length, centered=True)
               .extrude(rectangle_height))

# Step 6 & 7: Calculate the extrusion height and extrude the rectangle to form the final 3D model
extrusion_height = 0.475 * (1/2)
result = (cylinder
          .faces(">Z")  # Select the top face of the cylinder
          .workplane()  # Create a new workplane on the selected face
          .center(0, 0)  # Center the workplane
          .rect(rectangle_width, rectangle_length)
          .extrude(extrusion_height))

# Export the result as an STL file
result.val().exportStl("Const.stl")