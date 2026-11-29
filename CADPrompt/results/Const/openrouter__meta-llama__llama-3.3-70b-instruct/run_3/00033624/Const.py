from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 0.21429
width = 0.75
height = 0.21429
rect = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Extrude the rectangular base plate to create a 3D object.
obj = rect

# Step 3: Define the diameter of the cylindrical holes.
diameter = 0.05371
radius = diameter / 2

# Step 4: Position the first cylindrical hole close to one end of the rectangle with specified padding.
padding = 0.048699
hole1 = cq.Workplane("XY").circle(radius).extrude(height).translate((length / 2 - padding - radius, width / 2, 0))

# Step 5: Position the second cylindrical hole close to the other end of the rectangle with specified padding.
hole2 = hole1.mirror(cq.Vector(1, 0, 0))

# Step 6: Create the cylindrical holes in the rectangular object.
result = obj.cut(hole1).cut(hole2)

# Export the result as an STL file
result.val().exportStl("Const.stl")