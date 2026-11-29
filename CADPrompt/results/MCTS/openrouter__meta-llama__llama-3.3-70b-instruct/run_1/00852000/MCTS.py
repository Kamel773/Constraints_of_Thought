from cadquery import cq

# Step 1: Sketch a square with a length and width of 0.830095 units
result = cq.Workplane("XY").rect(0.830095, 0.830095)

# Step 2: Extrude the square sketch to a height of 0.1703531 units
result = result.extrude(0.1703531)

# Step 3: Cut a smaller square from the inside of the extruded shape with dimensions 0.676879 units by 0.676879 units and a depth of 0.105467 units
result = result.faces("<Z").workplane().rect(0.676879, 0.676879).extrude(-0.105467)

# Create a small circle with a diameter of 0.327945 units that is extruded to a height slightly less than the square, specifically 0.105467 units
circle = cq.Workplane("XY").circle(0.327945 / 2).extrude(0.105467)
result = result.union(circle)

# Create four smaller circles each with a diameter of 0.25606 units and a height of 0.094448 units
small_circle = cq.Workplane("XY").circle(0.25606 / 2).extrude(0.094448)
result = result.union(small_circle.translate((0.830095/2 - 0.25606/2, 0.830095/2 - 0.25606/2, 0.1703531 - 0.094448)))
result = result.union(small_circle.translate((-0.830095/2 + 0.25606/2, 0.830095/2 - 0.25606/2, 0.1703531 - 0.094448)))
result = result.union(small_circle.translate((0.830095/2 - 0.25606/2, -0.830095/2 + 0.25606/2, 0.1703531 - 0.094448)))
result = result.union(small_circle.translate((-0.830095/2 + 0.25606/2, -0.830095/2 + 0.25606/2, 0.1703531 - 0.094448)))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")