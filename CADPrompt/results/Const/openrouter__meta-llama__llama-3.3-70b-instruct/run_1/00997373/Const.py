from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 1.5
width = 0.016304
height = 1.22283
rectangle = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Define the diameter and position of the first cylindrical hole.
hole_diameter = 0.130435
hole1_x = 0.433378
hole1_y = 0.008152

# Step 3: Calculate the positions of the second and third cylindrical holes based on the given spacing.
hole_spacing = 0.195652
hole2_x = hole1_x
hole2_y = hole1_y + hole_spacing
hole3_x = hole1_x
hole3_y = hole2_y + hole_spacing

# Step 4: Create three cylindrical holes with the specified diameter and positions, centered through the width of the rectangle.
hole_radius = hole_diameter / 2
hole1 = cq.Workplane("XY").moveTo(hole1_x, width/2).circle(hole_radius).extrude(-height)
hole2 = cq.Workplane("XY").moveTo(hole2_x, width/2).circle(hole_radius).extrude(-height)
hole3 = cq.Workplane("XY").moveTo(hole3_x, width/2).circle(hole_radius).extrude(-height)

# Step 5: Subtract the cylindrical holes from the rectangular base plate to form the final object.
result = rectangle - hole1 - hole2 - hole3

# Export the result as an STL file
result.val().exportStl("Const.stl")