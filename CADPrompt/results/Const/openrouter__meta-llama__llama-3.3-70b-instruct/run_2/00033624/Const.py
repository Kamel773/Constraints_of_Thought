from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
rect = cq.Workplane("XY").rect(0.21429, 0.75)

# Step 2: Extrude the rectangular base plate to create a 3D object.
rect = rect.extrude(0.21429)

# Step 3: Define the diameter of the cylindrical holes.
diameter = 0.05371

# Step 4 & 5: Position the cylindrical holes close to the ends of the rectangle with specified padding.
hole1 = cq.Workplane("XY").circle(diameter/2).extrude(0.21429).translate((0.048699 + diameter/2, 0, 0))
hole2 = cq.Workplane("XY").circle(diameter/2).extrude(0.21429).translate((0.048699 + diameter/2 + 0.21429 - diameter, 0.75 - diameter/2 - 0.048699, 0))

# Step 6: Create the two cylindrical holes in the rectangular object.
result = rect.cut(hole1).cut(hole2)

# Export the result as an STL file.
result.val().exportStl("Const.stl")