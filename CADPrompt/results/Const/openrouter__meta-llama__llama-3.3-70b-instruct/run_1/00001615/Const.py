from cadquery import cq

# Step 1: Create a cylinder with specified dimensions.
result = cq.Workplane("XY").cylinder(0.3, 1.5)

# Step 2: Define the dimensions of the rectangular portion to be removed.
length = 0.235
width = 0.6
height = 0.292

# Step 3: Position the rectangular portion at the top center of the cylinder.
rectangle = (
    cq.Workplane("XY")
    .rect(width, length)
    .extrude(-height)
    .translate((0, 0, 1.5 - height))
)

# Step 4: Cut the rectangular portion out of the cylinder.
result = result.cut(rectangle)

# Export the result as an STL file.
result.val().exportStl("Const.stl")