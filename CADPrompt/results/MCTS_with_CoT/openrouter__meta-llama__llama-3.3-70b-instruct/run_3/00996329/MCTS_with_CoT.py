import cadquery as cq
# Define the dimensions of the L-shaped bracket
width = 0.333333
height = 0.083333
length = 0.75 - height
# Create a 2D sketch of the L-shaped bracket
sketch = (cq.Workplane("XY")
         .rect(width, height)
         .translate((0, height, 0))
         .rect(width, height))
# Extrude the 2D sketch to form the 3D bracket
result = sketch.extrude(length)
# Create a fillet on the sharp corner of the L-shaped bracket
corner_fillet = result.fillet(0.01)
# Export the final solid as an STL file
corner_fillet.val().exportStl("MCTS_with_CoT.stl")