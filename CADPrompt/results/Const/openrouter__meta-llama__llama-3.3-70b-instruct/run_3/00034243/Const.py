from cadquery import cq

# Step 1: Create the main cylinder with specified dimensions
main_cylinder = cq.Workplane("XY").circle(0.75).extrude(0.1)

# Step 2 & 3: Calculate the radius of the main cylinder and define the diameter and radius of the smaller cylindrical holes
radius_main_cylinder = 0.75
radius_hole = 0.0562

# Step 4: Calculate the offset distance for the holes from the center of the main cylinder
offset_distance = (radius_main_cylinder) - radius_hole - 0.041187

# Step 5: Position the four smaller cylindrical holes symmetrically around the center of the main cylinder in a square layout
hole1 = cq.Workplane("XY").center(offset_distance, offset_distance).circle(radius_hole).extrude(0.1)
hole2 = cq.Workplane("XY").center(-offset_distance, offset_distance).circle(radius_hole).extrude(0.1)
hole3 = cq.Workplane("XY").center(-offset_distance, -offset_distance).circle(radius_hole).extrude(0.1)
hole4 = cq.Workplane("XY").center(offset_distance, -offset_distance).circle(radius_hole).extrude(0.1)

# Combine the main cylinder and the holes
combined = main_cylinder.cut(hole1).cut(hole2).cut(hole3).cut(hole4)

# Step 6: Rotate the entire configuration by 45 degrees to align the square of holes diagonally relative to the main cylinder's axis
rotated = combined.rotate((0,0,1), (0,0,0), 45)

# Step 7: Rotate the part 90 degrees around the Y-axis
rotated_2 = rotated.rotate((0,1,0), (0,0,0), 90)

# Step 8: Adjust the position of the part to center it properly in the 3D space
final_part = rotated_2

# Export the final part as STL
final_part.val().exportStl("Const.stl")