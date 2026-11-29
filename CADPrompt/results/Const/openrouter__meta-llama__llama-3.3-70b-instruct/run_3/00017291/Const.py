from cadquery import cq

# Define the dimensions of the large cube.
cube_length = 0.747683
cube_width = 0.747683
cube_height = 0.747683

# Create the large cube shape.
cube = (cq.Workplane("XY")
           .rect(cube_length, cube_width)
           .extrude(cube_height))

# Calculate the dimensions of the right triangular prism.
prism_base_length = 0.498375
prism_base_height = 0.498375
prism_extrusion_length = cube_length

# Create the right triangular prism shape.
prism = (cq.Workplane("XY")
          .polygon(3, prism_base_length)
          .extrude(prism_extrusion_length)
          .translate((cube_length - prism_base_length, 0, 0)))

# Combine the cube and prism shapes to form the final object.
final_object = cube.union(prism)

# Save the final object as an STL file.
final_object.val().exportStl("Const.stl")