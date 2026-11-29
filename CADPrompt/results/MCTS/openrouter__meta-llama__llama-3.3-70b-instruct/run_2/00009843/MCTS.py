from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.40217 units in length, 0.062517 units in width, and extrude it to a height of 0.75 units to create the base part.
base_part = (cq.Workplane("XY").rect(1.40217, 0.062517).extrude(0.75))

# Step 2: Sketch a second rectangle with dimensions 1.27174 units in length and 0.103421 units in width on top of the first extruded rectangle, ensuring proper alignment and positioning.
second_part = (cq.Workplane("XY").rect(1.27174, 0.103421).extrude(0.75))

# Step 3: Sketch an isosceles trapezoid on top of the second rectangle with a base width of 1.33696 units, a top width slightly smaller than the base, and an angle of 72 degrees, then extrude it to a height of 0.75 units.
trapezoid_part = (cq.Workplane("XY").moveTo(0, 0.5).lineTo(0.66848, 0.5).lineTo(0.66848, -0.16848).lineTo(0, -0.16848).close().extrude(0.75))

# Step 4: Position the trapezoid on top of the second rectangle, ensuring its width is centered and slightly longer than the width of the second rectangle, to complete the 3D object.
result = base_part.union(second_part.translate((0, 0, 0.75))).union(trapezoid_part.translate((0, 0, 1.5)))
result.val().exportStl("MCTS.stl")