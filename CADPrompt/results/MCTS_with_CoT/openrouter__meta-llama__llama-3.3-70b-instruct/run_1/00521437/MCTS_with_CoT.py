import cadquery as cq
# Create a base sketch for the rectangle with dimensions of approximately 0.03547 units in length, 1.27689 units in width.
base_sketch = cq.Workplane('XY').rect(0.03547, 1.27689)
# Extrude the base sketch to a height of approximately 0.14188 units to form the thin plate.
plate = base_sketch.extrude(0.14188)
# Sketch two symmetric rectangles on the extruded plate for creating holes.
hole_sketch = cq.Workplane('XY').rect(0.03547, 0.5677508).center(0.5 * 1.27689 - 0.283935 - 0.047292 / 2, 0)
# Create the second hole symmetric to the first one
hole_sketch2 = cq.Workplane('XY').rect(0.03547, 0.5677508).center(0.5 * 1.27689 + 0.283935 + 0.047292 / 2, 0)
# Extrude the sketched rectangles negatively to create the rectangular holes in the thin plate.
result = plate - hole_sketch.extrude(-0.094585) - hole_sketch2.extrude(-0.094585)
# Translate the final part so that it is centered with an offset of 0.111555 units in the y-direction and centered in the z-direction based on the height of the rectangle.
final_result = result.translate((0, 0.111555, -0.07094))
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl").
final_result.val().exportStl("MCTS_with_CoT.stl")