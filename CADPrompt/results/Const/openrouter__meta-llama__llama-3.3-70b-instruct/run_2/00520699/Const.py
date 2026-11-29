from cadquery import cq

# Step 1: Create a circle with a diameter of 0.15 units for the base of the thermometer
result = cq.Workplane('XY').circle(0.15 / 2).extrude(0.0375)

# Step 2 & 3: Extrude the circle to a height of 0.0375 units to form a small cylinder and create a rectangle with dimensions
rect = cq.Workplane('XY').rect(0.691425, 0.093715).extrude(0.02625)

# Step 4: Position the rectangle at the top edge of the circle, extending from it
assembly = result.union(rect.translate((0, 0, 0.0375 - 0.02625 / 2)))

# Step 5: Extrude the rectangle slightly less than the cylinder (already considered in step 4)

# Step 6: Rotate the entire assembly for proper orientation
final_assembly = assembly.rotate((0, 0, 0), (0, 1, 0), 90)

# Save the output
final_assembly.val().exportStl("Const.stl")