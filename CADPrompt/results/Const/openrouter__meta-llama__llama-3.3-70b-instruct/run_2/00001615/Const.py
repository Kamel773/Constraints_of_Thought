from cadquery import cq

cq.UnitSystem = 'mm'

# Step 1: Create a cylinder with specified dimensions
height = 1.5
radius = 0.3
cylinder = cq.Workplane("XY").cylinder(radius, height)

# Step 2: Calculate the radius of the cylinder (already done above)

# Step 3: Define the dimensions of the rectangular portion to be removed
length = 0.235
width = 0.6
rect_height = 0.292

# Step 4: Position the rectangular portion at the top center of the cylinder
rectangle = (
    cq.Workplane("XY")
   .rect(width, length)
   .extrude(-rect_height)
   .translate((0, 0, height - rect_height))
)

# Step 5: Cut the rectangular portion out of the cylinder
result = cylinder.cut(rectangle)

# Export the result as an STL file
result.val().exportStl("Const.stl")