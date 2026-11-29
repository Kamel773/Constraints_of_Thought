import cadquery as cq
from cadquery import cq
# Create a sketch of a long rectangle with a length of 0.051687 units and a width of 0.120604 units.
rect = cq.Workplane("XY").rect(0.120604, 0.051687).extrude(0.75)
# Create a sketch of an isosceles trapezium with a base length of 0.051687 units and attach it to the shorter edge of the rectangle
trap = cq.Workplane("XY").moveTo(0, 0).line(0.051687, 0).line(0, 0.01).line(-0.051687, 0).close().extrude(0.75)
# Combine the rectangle and trapezium sketches
combined = rect.union(trap)
# Add fillets to the sharp edges of the extruded object to smooth its corners.
result = combined.fillet(0.01)
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")