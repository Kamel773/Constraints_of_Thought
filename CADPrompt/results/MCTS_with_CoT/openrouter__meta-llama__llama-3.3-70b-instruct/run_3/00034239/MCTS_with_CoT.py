import cadquery as cq
# Create a rectangular base with dimensions 1.5 units in length, 1.2 units in width, and 0.15 units in height.
result = cq.Workplane('XY').rect(1.5, 1.2).extrude(0.15)
# Create a sketch for the large circular hole and two smaller circular holes on the center of the rectangular base
hole1 = cq.Workplane('XY').circle(0.3375).extrude(-0.15)
hole2 = cq.Workplane('XY').center(0.4635, 0).circle(0.0984).extrude(-0.15)
hole3 = cq.Workplane('XY').center(-0.4635, 0).circle(0.0984).extrude(-0.15)
# Extrude the large circular hole and two smaller circular holes through the rectangular base solid.
result = result.cut(hole1).cut(hole2).cut(hole3)
# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")