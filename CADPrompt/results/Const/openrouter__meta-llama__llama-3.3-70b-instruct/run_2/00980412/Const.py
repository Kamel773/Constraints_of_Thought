from cadquery import cq

# Step 1: Create a right-angled triangular sketch with specified dimensions
base_length = 0.037173
height = 0.759401
triangle = cq.Sketch()
triangle.segment((0, 0), (base_length, 0))
triangle.segment((base_length, 0), (0, height))
triangle.segment((0, height), (0, 0))

# Step 2: Hollow the triangular sketch to prepare for extrusion
hollow_triangle = triangle.close()

# Step 3: Extrude the hollow triangular sketch to form the 3D object
thickness = 0.015931
result = cq.Workplane('XY').add(hollow_triangle).extrude(thickness)

# Step 4: Validate the height of the triangle is more than twice its base
assert height > 2 * base_length, 'Height of the triangle must be more than twice its base'

# Export the result as an STL file
result.val().exportStl('Const.stl')