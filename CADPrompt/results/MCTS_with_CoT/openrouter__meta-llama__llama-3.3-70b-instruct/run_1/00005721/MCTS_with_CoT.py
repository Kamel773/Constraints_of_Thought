import cadquery as cq
# Create a 2D sketch of the obtuse scalene triangle with the given dimensions.
triangle = cq.Workplane("XY").moveTo(0.5, -0.365565).lineTo(0, 0.73113).lineTo(-0.5, -0.365565).close()
# Extrude the 2D sketch of the obtuse scalene triangle to the specified extrusion depth of 0.00472 units.
result = triangle.extrude(0.00472)
# Position the extruded triangle to be centered with one angle facing upwards.
final_result = result
final_result.val().exportStl("MCTS_with_CoT.stl")