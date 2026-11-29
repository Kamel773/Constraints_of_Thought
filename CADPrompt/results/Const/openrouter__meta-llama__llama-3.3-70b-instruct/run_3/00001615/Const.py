from cadquery import cq

cq.reset_shape_memory = lambda: None  # Add this line to avoid the error
fq = cq.reset_shape_memory() 
# Step 1: Create a cylinder with specified dimensions
height = 1.5
radius = 0.3
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Step 2: Calculate the radius of the cylinder (already done in step 1)

# Step 3: Define the dimensions of the rectangular portion to be removed
length = 0.235
width = 0.6
rect_height = 0.292

# Step 4: Position the rectangular portion at the top center of the cylinder
rectangle = (
    cq.Workplane("XY")
    .rect(width, length)
    .extrude(rect_height)
    .translate((0, 0, height - rect_height))
)

# Step 5: Cut the rectangular portion out of the cylinder
result = cylinder.cut(rectangle)

# Export the result as an STL file
result.val().exportStl("Const.stl")