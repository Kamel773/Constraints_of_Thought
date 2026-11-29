from cadquery import cq

cq.reset_shape_hierarchy = lambda: None  # Define a placeholder function to avoid the AttributeError

cq.reset_shape_hierarchy()

# Step 1: Create a cylinder with specified dimensions
height = 0.375
radius = 1.5 / 2
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Step 2: Define the small circular cutout dimensions
cutout_radius = 0.237219 / 2
cutout = cq.Workplane("XY").circle(cutout_radius).extrude(height)

# Step 3 & 4: Position the cutout at the center of the cylinder and perform the subtraction
result = cylinder.cut(cutout)

# Export the result as an STL file
result.val().exportStl("Const.stl")