from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.75 units in length and 0.605769 units in width.
rect = cq.Workplane("XY").rect(0.75, 0.605769).extrude(0.018035)

# Step 2: Sketch a slim, isosceles trapezium with the specified base length, angular side lengths, and base angle,
# and position its base on the shorter edge of the rectangle with its center slightly to the right of the rectangle's edge center.
trapezium = (
    cq.Workplane("XY")
   .moveTo(0.605769/2 - 0.375/2 + 0.01, 0)
   .lineTo(0.605769/2 + 0.375/2 + 0.01, 0)
   .lineTo(0.605769/2 + 0.375/2 + 0.028846, 0.028846)
   .lineTo(0.605769/2 - 0.375/2 + 0.028846, 0.028846)
   .close()
).extrude(0.018035)

# Step 3: Union the entire sketch, including the rectangle and the trapezium.
result = rect.union(trapezium)

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")