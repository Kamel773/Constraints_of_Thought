from cadquery import cq

# Step 1: Create the first cylinder
cylinder1 = cq.Workplane("XY").circle(0.249945 / 2).extrude(0.75)

cylinder1_diameter = 0.249945
cylinder1_width = 0.75

# Step 2: Create the second cylinder with the same dimensions as the first but translated along the Z-axis.
cylinder2 = (cq.Workplane("XY").circle(0.249945 / 2).extrude(0.75)).translate((0, 0, 0.125404))

cylinder2_diameter = 0.249945
cylinder2_width = 0.75
cylinder2_translation_z = 0.125404

# Step 3: Subtract the second cylinder from the first to form a crescent shape.
crescent_shape = cylinder1.cut(cylinder2)

# Step 4: Translate the resulting crescent shape to center it.
final_translation_y = -0.75 / 2
final_shape = crescent_shape.translate((0, final_translation_y, 0))

# Export the final shape as an STL file
final_shape.val().exportStl("Const.stl")