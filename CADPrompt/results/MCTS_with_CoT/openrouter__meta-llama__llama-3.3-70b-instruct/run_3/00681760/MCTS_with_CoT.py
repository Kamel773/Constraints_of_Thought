import cadquery as cq
# Create a rectangle with dimensions 0.525 units in length, 0.75 units in width, and 0.1125 units in height
rect = cq.Workplane('XY').rect(0.525, 0.75).extrude(0.1125)
# Create a sketch of an isosceles trapezium where the longer base is equal to the rectangle's length (0.525 units) and the shorter base is 0.3 units
trap = cq.Workplane('XY').moveTo(0.1125, 0).lineTo(0.1125 + 0.3 / 2, 0.1125).lineTo(0.1125 + 0.525 / 2, 0.1125).lineTo(0.1125 + 0.525 / 2 - 0.3 / 2, 0).close()
# Attach the smaller base of the trapezium to one of the longer edges of the rectangle
combined = rect.union(trap.extrude(0.75))
# Extrude this entire sketch by the width of the rectangle (0.75 units) to form the 3D object
result = combined
# Export the final solid using .val().exportStl()
result.val().exportStl("MCTS_with_CoT.stl")