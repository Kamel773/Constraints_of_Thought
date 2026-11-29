from cadquery import cq

# Step 1: Create a square base plate with specified dimensions.
result = cq.Workplane("XY").rect(0.830095, 0.830095)

# Step 2: Extrude the square base to the specified height.
result = result.extrude(0.1703531)

# Step 3: Hollow out the inside of the shape by cutting a smaller square.
result = result.faces("<Z").workplane().rect(0.676879, 0.676879).cutBlind(-0.105467)

# Step 4: Center a small circle at the bottom of the square.
circle = cq.Workplane("XY").circle(0.327945 / 2).extrude(0.105467)
result = result.union(circle.translate((0, 0, 0)))

# Step 5: Create four smaller circles with specified dimensions and positioning.
smaller_circle = cq.Workplane("XY").circle(0.25606 / 2).extrude(0.094448)
result = result.union(smaller_circle.translate((0.2765175, 0.2765175, 0.1703531)))
result = result.union(smaller_circle.translate((-0.2765175, 0.2765175, 0.1703531)))
result = result.union(smaller_circle.translate((0.2765175, -0.2765175, 0.1703531)))
result = result.union(smaller_circle.translate((-0.2765175, -0.2765175, 0.1703531)))

# Step 6: Position the smaller circles near the corners of the square.
result = result.val()
result.exportStl("Const.stl")