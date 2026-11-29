from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.40217 units in length, 0.062517 units in width, and then extrude it to a height of 0.75 units to form the base of the object.
base = cq.Workplane("XY").rect(1.40217, 0.062517).extrude(0.75)

# Step 2: Sketch a second rectangle with dimensions 1.27174 units in length and 0.103421 units in width on top of the first extruded rectangle, ensuring proper alignment and offset.
second_rect = cq.Workplane("XY").rect(1.27174, 0.103421).extrude(0.75)

# Step 3: Sketch an isosceles trapezoid on top of the second rectangle with a base width of 1.33696 units, a top width slightly smaller than the base, and an angle of 72 degrees, then extrude it to a height of 0.75 units.
trapezoid = (cq.Workplane("XY")
               .moveTo(0, 0)
               .lineTo(1.33696/2, 0)
               .lineTo(1.33696/2 - (1.33696 - 1.2)/2, 0.75)
               .lineTo(-1.33696/2 + (1.33696 - 1.2)/2, 0.75)
               .lineTo(-1.33696/2, 0)
               .close()
               .extrude(0.75))

# Step 4: Position the extruded trapezoid on top of the second rectangle, ensuring its width is slightly longer than the width of the second rectangle and properly aligned with the base.
result = base.union(second_rect.translate((0, 0, 0.75))).union(trapezoid.translate((0, -0.02, 1.5)))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")