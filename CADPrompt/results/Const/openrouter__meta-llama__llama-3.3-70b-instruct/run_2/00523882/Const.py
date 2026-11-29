from cadquery import cq

# Define the first trapezoidal prism's dimensions
base_length_1 = 1.11043
top_length_1 = 0.55953
height_1 = 0.625913
width_1 = 1.0011

# Define the second trapezoidal prism's dimensions
base_length_2 = 1.27908
top_length_2 = 0.619642
height_2 = 0.75
width_2 = 0.201835

# Create the first trapezoidal prism
trapezoid_1 = (cq.Workplane("XY")
               .rect(base_length_1, width_1)
               .extrude(height_1)
               .faces("<Z")
               .rect(top_length_1, width_1)
               .extrude(-height_1)
               .combine()
               )

# Create the second trapezoidal prism
trapezoid_2 = (cq.Workplane("XY")
               .rect(base_length_2, width_2)
               .extrude(height_2)
               .faces("<Z")
               .rect(top_length_2, width_2)
               .extrude(-height_2)
               .combine()
               )

# Translate the second trapezoid to align with the first trapezoid
translation_x = 0.5 * (base_length_1 - base_length_2)
translation_y = 0
translation_z = 0

# Rotate the second trapezoid to align properly with the first trapezoid
rotation_x = 0
rotation_y = 0
rotation_z = 0

# Attach the second trapezoid to one side of the first trapezoid
attached_trapezoids = trapezoid_1.union(trapezoid_2.translate((translation_x, translation_y, translation_z)))

# Export the result
result = attached_trapezoids.val()
result.exportStl("Const.stl")