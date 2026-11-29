from cadquery import cq

# Step 1: Sketch the base of the large cube
_cube_length = 0.747683
_cube_base = cq.Workplane("XY").rect(_cube_length, _cube_length)

# Step 2: Extrude the cube's base sketch to a height of 0.747683 units to create the large cube
_cube = _cube_base.extrude(_cube_length)

# Step 3: Sketch the base of the right triangular prism
_prism_base_length = 0.498375
_prism_base_height = 0.498375
_prism_base = cq.Workplane("XY").move(0, _cube_length - _prism_base_height).line(_prism_base_length, 0).line(0, _prism_base_height).close()

# Step 4: Extrude the triangular prism's base sketch to a length of 0.747683 units to create the right triangular prism and position it to touch the large cube
_prism = _prism_base.extrude(_cube_length)

# Combine the cube and prism into a single object
_result = _cube.union(_prism)

# Save the result as an STL file
_result.val().exportStl("MCTS.stl")