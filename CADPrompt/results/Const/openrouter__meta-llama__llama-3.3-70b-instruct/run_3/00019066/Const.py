from cadquery import cq

# Step 1: Create a rectangular base with a length of 0.345 units and a width of 0.0024 units.
rect_base = cq.Workplane("XY").rect(0.345, 0.0024).extrude(0.001)

# Step 2: Extrude the rectangle marginally to create a 3D object.
rect_extruded = rect_base

# Step 3: Determine the dimensions of the small rectangular rod based on the given constraints.
rod_length = 0.00375
rod_width = 0.75
rod_height = 3 * 0.345

# Step 4: Create the small rectangular rod at one corner of the rectangle, pointing upwards.
rod = cq.Workplane("XY").rect(rod_length, rod_width).extrude(rod_height)

# Step 5: Combine the rectangular base and the small rectangular rod into a single 3D object.
result = rect_extruded.union(rod.translate((0, 0, 0.001)))

# Export the result as an STL file
result.val().exportStl("Const.stl")