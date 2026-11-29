from cadquery import cq

# Step 1: Sketch a rectangle with dimensions of approximately 0.03547 units in length and 1.27689 units in width on the xy-plane to serve as the base of the thin plate.
base_sketch = cq.Workplane("XY").rect(0.03547, 1.27689)

# Step 2: Extrude the base sketch to a height of approximately 0.14188 units to form the thin plate.
plate = base_sketch.extrude(0.14188)

# Step 3: Sketch two symmetric rectangles on the top face of the plate, each with dimensions of 0.03547 units in length and 0.5677508 units in width, spaced apart by a padding of approximately 0.047292 units and positioned to create the desired holes.
hole_sketch1 = cq.Workplane("XY").rect(0.03547, 0.5677508).translate((0.27689 - 0.2835529, 0))
hole_sketch2 = cq.Workplane("XY").rect(0.03547, 0.5677508).translate((0.27689 + 0.2835529 + 0.047292, 0))

# Step 4: Extrude the two symmetric rectangles negatively to create the desired holes in the thin plate, then translate the final part so that it is centered with an offset of 0.111555 units in the y-direction and centered in the z-direction based on the height of the rectangle.
result = plate.cut(hole_sketch1.extrude(-0.14188)).cut(hole_sketch2.extrude(-0.14188)).translate((0, 0.111555, -0.07094))
result.val().exportStl("MCTS.stl")