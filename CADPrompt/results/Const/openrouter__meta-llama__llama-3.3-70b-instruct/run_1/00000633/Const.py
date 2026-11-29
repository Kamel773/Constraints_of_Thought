from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 0.75
width = 0.1875
height = 0.00391
rectangle = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Add a centered cylindrical hole along the Z-axis with specified diameter.
hole_diameter = 0.12512
hole_radius = hole_diameter / 2
hole_height = height
cylinder = cq.Workplane("XY").circle(hole_radius).extrude(hole_height)

# Step 3: Ensure the cylindrical hole is fully embedded within the rectangular block.
# This step is already considered in the creation of the cylinder.

# Step 4: Apply Boolean subtraction to create the final shape with the hole.
final_shape = rectangle - cylinder

# Export the final shape as an STL file.
final_shape.val().exportStl("Const.stl")