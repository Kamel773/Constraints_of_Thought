from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.75 units in length and 0.605769 units in width.
rect = cq.Workplane("XY").rect(0.75, 0.605769)

# Step 2: Sketch a slim, isosceles trapezium with the specified dimensions on the shorter edge of the rectangle, 
# positioning its center slightly to the right of the edge's center.
trapezium = (
    cq.Workplane("XY")
  .moveTo(0.375/2 + 0.028846/2, 0.605769/2)
  .lineTo(0.375/2 + 0.028846/2 + 0.028846, 0.605769/2 - 0.028846)
  .lineTo(-0.375/2 + 0.028846/2 + 0.028846, 0.605769/2 - 0.028846)
  .lineTo(-0.375/2 + 0.028846/2, 0.605769/2)
  .close()
)

# Combine the rectangle and trapezium sketches
combined_sketch = rect.union(trapezium.val())

# Step 3: Extrude the combined sketch of the rectangle and trapezium by approximately 0.018035 units to create a 3D object.
result = combined_sketch.extrude(0.018035)

# Save the result as an STL file
result.val().exportStl("MCTS.stl")