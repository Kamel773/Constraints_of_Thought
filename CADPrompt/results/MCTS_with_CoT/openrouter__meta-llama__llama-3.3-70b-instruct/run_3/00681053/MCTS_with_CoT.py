import cadquery as cq; import numpy as np; 
# Create two rectangles with specified dimensions to form the base of the open book shape.
rect1 = cq.Workplane('XY').rect(0.46077, 0.75).extrude(0.048077); rect2 = cq.Workplane('XY').rect(0.46077, 0.75).extrude(0.048077);
# Apply a transformation to position and orient the extruded rectangles, ensuring they form an open book shape with a single connecting edge simulating the spine.
rect2 = rect2.rotate((0, 0, 0), (0, 0, 1), 120).translate((0.230385, 0, 0));
# Combine the two rectangles to form the open book shape.
result = rect1.union(rect2);
# Add a fillet to the connecting edge of the two rectangles to smooth the spine of the book.
result = result.fillet(0.01);
# Export the final solid using.val().exportStl().
result.val().exportStl("MCTS_with_CoT.stl")