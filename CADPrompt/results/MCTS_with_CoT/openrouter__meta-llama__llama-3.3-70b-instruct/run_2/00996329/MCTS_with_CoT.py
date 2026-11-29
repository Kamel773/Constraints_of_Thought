import cadquery as cq
# Define the dimensions of the L-shaped bracket
width = 0.333333
height = 0.083333
length = 0.75 - height
# Create a 2D sketch of the L-shaped bracket
sketch = (cq.Workplane("XY")
          .rect(width, height).extrude(height)
          .union(cq.Workplane("XY")
                  .translate((0, height))
                  .rect(height, length).extrude(height)))
# Add fillets to the edges of the L-shaped bracket
filleted_bracket = sketch.fillet(0.01)
# Export the final solid as an STL file
filleted_bracket.val().exportStl("MCTS_with_CoT.stl")