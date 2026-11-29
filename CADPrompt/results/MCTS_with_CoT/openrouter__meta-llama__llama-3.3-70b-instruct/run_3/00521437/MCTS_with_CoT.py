import cadquery as cq
# Create a base sketch with a rectangle of dimensions 0.03547 units in length, 1.27689 units in width
base_sketch = cq.Workplane("XY").rect(0.03547, 1.27689)
# Extrude the base sketch to a height of 0.14188 units to form the thin plate
plate = base_sketch.extrude(0.14188)
# Create a new sketch on the top face of the extruded plate with two symmetric rectangles of dimensions 0.03547 units in length, 0.5677508 units in width
hole_sketch1 = cq.Workplane("XY").rect(0.03547, 0.5677508).translate((0.27689 - 0.047292 - 0.03547 / 2, 0))
hole_sketch2 = cq.Workplane("XY").rect(0.03547, 0.5677508).translate((0.27689 + 0.047292 + 0.03547 / 2, 0))
# Extrude the sketched rectangles on the top face of the plate negatively to create two rectangular holes
result = plate.faces(">Z").workplane().rect(0.03547, 0.5677508).translate((0.27689 - 0.047292 - 0.03547 / 2, 0)).cutThruAll().faces(">Z").workplane().rect(0.03547, 0.5677508).translate((0.27689 + 0.047292 + 0.03547 / 2, 0)).cutThruAll()
# Translate the final part so that it is centered with an offset of 0.111555 units in the y-direction and centered in the z-direction based on the height of the rectangle
result = result.translate((0, 0.111555, -0.14188 / 2))
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")