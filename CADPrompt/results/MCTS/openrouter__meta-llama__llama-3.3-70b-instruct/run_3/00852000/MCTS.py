from cadquery import cq

# Step 1: Sketch a square with a length and width of 0.830095 units on the X-Y plane as the base shape.
result = cq.Workplane("XY").rect(0.830095, 0.830095)

# Step 2: Extrude the sketched square to a height of 0.1703531 units to create the main body of the object.
result = result.extrude(0.1703531)

# Step 3: Cut a smaller square with dimensions 0.676879 units by 0.676879 units and a depth of 0.105467 units from the inside of the extruded square to hollow it out.
result = (result
     .faces("<Z").workplane().rect(0.676879, 0.676879).cutBlind(-0.105467)
     .faces("<Z").workplane().rect(0.676879, 0.676879).extrude(0.105467)
    )

# Step 4: Create a small circle with a diameter of 0.327945 units centered at the bottom of the square and extrude it to a height of 0.105467 units
small_circle = (cq.Workplane("XY")
                .circle(0.327945 / 2).extrude(0.105467)
                )

# Create four smaller circles each with a diameter of 0.25606 units and a height of 0.094448 units positioned symmetrically near the corners on top of the square
small_circles = (
    cq.Workplane("XY")
    .moveTo(-0.4150475, -0.4150475).circle(0.25606 / 2).extrude(0.094448)
    .union(
        cq.Workplane("XY")
        .moveTo(0.4150475, -0.4150475).circle(0.25606 / 2).extrude(0.094448)
    )
    .union(
        cq.Workplane("XY")
        .moveTo(0.4150475, 0.4150475).circle(0.25606 / 2).extrude(0.094448)
    )
    .union(
        cq.Workplane("XY")
        .moveTo(-0.4150475, 0.4150475).circle(0.25606 / 2).extrude(0.094448)
    )
)

# Combine all the shapes
result = result.union(small_circle).union(small_circles)

# Save the result as an STL file
result.val().exportStl("MCTS.stl")