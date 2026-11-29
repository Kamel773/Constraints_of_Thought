import cadquery as cq; import numpy as np; 
# Create two rectangles with the specified dimensions to form the base of the open book shape.
rect1 = cq.Workplane('XY').rect(0.46077, 0.75).extrude(0.048077); rect2 = cq.Workplane('XY').rect(0.46077, 0.75).extrude(0.048077); 
# Position and orient the rectangles to form an obtuse angle, simulating the open book shape.
rect1 = rect1.translate((0, 0, 0.048077)); rect2 = rect2.rotate((0, 0, 0), (0, 0, 1), 45).translate((0.230385, 0, 0.048077)); 
# Extrude the sketch of the two angled rectangles to create a 3D solid with a single edge where they connect, simulating the spine of the book.
result = rect1.union(rect2); 
# Add a thin rectangular solid to the edge where the two rectangles connect, to simulate the book's spine.
spine = cq.Workplane('XY').rect(0.01, 0.75).extrude(0.096154); spine = spine.translate((0.230385, 0, 0.024077)); result = result.union(spine); 
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")