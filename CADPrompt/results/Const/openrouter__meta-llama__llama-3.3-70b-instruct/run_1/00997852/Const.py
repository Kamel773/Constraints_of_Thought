from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
base_length = 1.5
base_width = 0.153061
base_height = 0.918367
base_rect = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

# Step 2: Sketch a smaller rectangle on top of the base, centered at the same point.
small_length = 1.43878
small_width = 0.841837
small_rect = cq.Workplane("XY").rect(small_length, small_width).center(base_length/2, base_width/2)

# Step 3: Extrude the smaller rectangle upwards to form a tiered appearance.
ext_height = 0.229592
extrude = small_rect.extrude(ext_height)

# Combine the base and extruded rectangles
result = base_rect.union(extrude)

# Export the result as an STL file
result.val().exportStl("Const.stl")