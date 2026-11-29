from cadquery import cq

# Create a rectangular base plate with specified dimensions
length = 0.74999
width = 0.73843
height = 0.11078
fillet_radius = 0.038

# Step 1: Create a workplane to define the base plate
wp = cq.Workplane("XY").rect(length, width)

# Step 2: Extrude the rectangular base plate to the specified height
shape = wp.extrude(height)

# Step 3: Apply a fillet to the edges of the extruded shape
shape = shape.fillet(fillet_radius)

# Step 4 & 5: The fillet is applied to all edges of the shape, and the resulting shape is a rounded square with the specified dimensions and fillet
result = shape.val()

# Export the resulting shape as an STL file
result.exportStl("Const.stl")