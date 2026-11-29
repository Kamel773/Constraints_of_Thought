from cadquery import cq

# Step 1: Sketch a rectangle with dimensions of approximately 0.03547 units in length and 1.27689 units in width on the xy-plane to serve as the base shape for the extruded plate.
result = cq.Workplane("XY").rect(0.03547, 1.27689)

# Step 2: Extrude the base sketch to a height of approximately 0.14188 units to form the thin plate.
result = result.extrude(0.14188)

# Step 3: Sketch two symmetric rectangles on the top face of the extruded plate, each with dimensions of 0.03547 units in length and 0.5677508 units in width, positioned to create two rectangular holes with the specified padding and offset from the edges of the plate.
hole1 = cq.Workplane("XY").rect(0.03547, 0.5677508).extrude(0.14188).translate((0.111555 - 0.283875 - 0.047292 / 2, 0, 0))
hole2 = cq.Workplane("XY").rect(0.03547, 0.5677508).extrude(0.14188).translate((0.111555 + 0.283875 + 0.047292 / 2, 0, 0))
holes = hole1.union(hole2)

# Step 4: Extrude the two symmetric rectangles negatively to create the rectangular holes in the original extruded plate, then translate the final part to center it with the specified offset in the y-direction and centered in the z-direction based on the height of the rectangle.
result = result.cut(holes).translate((0, 0.111555, -0.07094))

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")