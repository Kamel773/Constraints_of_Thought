from cadquery import cq

# Sketch a parallelogram defined by the points
points = [(0.6147, 0), (1.500795, 0), (0.886095, 0.354438), (0, 0.354438)]
result = cq.Workplane('XY').polyline(points).close().extrude(0.425326)

# Draw a square inside this extruded parallelogram with dimensions 0.306589 units by 0.25874 units
square = cq.Workplane('XY').rect(0.306589, 0.25874).extrude(-0.425326)

# Negatively extrude the square (remove material) to create a square-shaped hole going through the extruded parallelogram,
# aligning the square centrally within the parallelogram and ensuring the hole spans the entire height of the parallelogram
final_result = result.cut(square.val().translate((0.5 * (1.500795 - 0.6147) - 0.153, 0.1765 - 0.127218, 0)))
final_result.val().exportStl('CoT_RS.stl')