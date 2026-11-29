from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
rect_base = cq.Workplane("XY").rect(0.21429, 0.75).extrude(0.21429)

# Step 2: Extrude the rectangular base plate.
extruded_shape = rect_base

# Step 3: Define the diameter and position of the first cylindrical hole.
hole1_diameter = 0.05371
hole1_center_x = 0.048699 + 0.05371/2
hole1_center_y = 0.75/2
hole1_center_z = 0.21429/2
hole1_center = (hole1_center_x, hole1_center_y, hole1_center_z)

# Step 4: Define the diameter and position of the second cylindrical hole.
hole2_diameter = 0.05371
hole2_center_x = 0.21429 - 0.048699 - 0.05371/2
hole2_center_y = 0.75/2
hole2_center_z = 0.21429/2
hole2_center = (hole2_center_x, hole2_center_y, hole2_center_z)

# Step 5: Create the first cylindrical hole.
hole1 = cq.Workplane("XY").circle(hole1_diameter/2).extrude(0.21429)
hole1 = hole1.translate((hole1_center_x, hole1_center_y, hole1_center_z))

# Step 6: Create the second cylindrical hole.
hole2 = cq.Workplane("XY").circle(hole2_diameter/2).extrude(0.21429)
hole2 = hole2.translate((hole2_center_x, hole2_center_y, hole2_center_z))

# Step 7: Subtract the cylindrical holes from the extruded rectangular base plate.
final_shape = extruded_shape - hole1 - hole2

final_shape.val().exportStl("Const.stl")