from cadquery import cq

# Step 1: Create a thin rectangular plate
rect_plate = cq.Workplane("XY").rect(0.75, 0.605769).extrude(0.01)

# Step 2: Sketch a slim, isosceles trapezium and extrude it to create a solid
trapezium = (cq.Workplane("XY")
             .moveTo(0.605769/2 - 0.375/2 + 0.01, 0)
             .lineTo(0.605769/2 - 0.375/2 + 0.01 + 0.028846, 0.028846)
             .lineTo(0.605769/2 + 0.375/2 - 0.028846, 0.028846)
             .lineTo(0.605769/2 + 0.375/2, 0)
             .close()
             .extrude(0.01))  # Extrude the trapezium to create a solid

# Combine the rectangular plate and the trapezium
combined_sketch = rect_plate.union(trapezium)

# Step 3: Extrude is removed as the union of solid does not need to be extruded again
result = combined_sketch

# Export the result as an STL file
result.val().exportStl("MCTS.stl")