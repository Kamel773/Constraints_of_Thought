from cadquery import cq

cq = cq

# Step 1: Create a large cube with specified dimensions
length = 0.747683
width = 0.747683
height = 0.747683
cube = cq.Workplane('XY').rect(length, width).extrude(height)

# Step 2: Calculate dimensions for the triangular prism
prism_length = length
prism_base_length = 0.498375
prism_height = 0.498375

# Step 3: Create a right triangular prism with calculated dimensions
prism = (cq.Workplane('XY')
           .polyline([(0, 0), (prism_base_length, 0), (prism_base_length / 2, prism_height)])
           .close()
           .extrude(prism_length))

# Step 4: Position the triangular prism to touch the cube
prism = prism.translate((length - prism_base_length, -width / 2 + prism_base_length / 2, 0))

# Step 5: Combine the cube and triangular prism into a single object
combined_object = cube.union(prism)

# Export the combined object as an STL file
combined_object.val().exportStl('Const.stl')