import cadquery as cq
# Create the base rectangle
base_rect = cq.Workplane('XY').rect(1.40217, 0.062517).extrude(0.75)
# Create the second rectangle on top of the base
second_rect = cq.Workplane('XY').rect(1.27174, 0.103421).extrude(0.75)
# Create the trapezoid on top of the second rectangle
trapezoid = (cq.Workplane('XY').moveTo(0, 0.053089).line(1.33696, 0).threePointArc((0.66848, 0.72629), (0, 1.02955))
              .line(-1.33696, 0).close().extrude(0.75))
# Combine the three parts into a single object
result = base_rect.union(second_rect).union(trapezoid)
# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")