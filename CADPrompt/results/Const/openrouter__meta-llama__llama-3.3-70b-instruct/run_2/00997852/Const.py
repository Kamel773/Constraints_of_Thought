from cadquery import cq

# Step 1: Create the base plate
base_length = 1.5
base_width = 0.153061
base_height = 0.918367
base = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

# Step 2: Define the dimensions and position of the smaller rectangle
smaller_length = 1.43878
smaller_width = 0.841837
smaller_height = 0.229592
smaller_rectangle = cq.Workplane("XY").rect(smaller_length, smaller_width).extrude(smaller_height)

# Center the smaller rectangle on the base plate
smaller_rectangle = smaller_rectangle.translate((base_length / 2 - smaller_length / 2, base_width / 2 - smaller_width / 2, base_height))

# Step 3: Extrude the smaller rectangle upwards to form the tiered appearance
smaller_extrusion = smaller_rectangle

# Step 4: Combine the base and the extruded smaller rectangle into a single object
result = base.union(smaller_extrusion)

# Save the result as an STL file
result.val().exportStl("Const.stl")