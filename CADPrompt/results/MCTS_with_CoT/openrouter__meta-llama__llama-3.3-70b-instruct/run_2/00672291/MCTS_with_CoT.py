import cadquery as cq
# Create a 2D sketch of the L-shaped bracket with the specified dimensions.
L_bracket_sketch = (
    cq.Sketch()
   .segment((0, 0), (0.75, 0))
   .segment((0.75, 0), (0.75, 0.015))
   .segment((0.75, 0.015), (0.6, 0.015))
   .segment((0.6, 0.015), (0.6, 0))
   .segment((0.6, 0), (0, 0))
   .close()
)
# Extrude the L-shaped sketch to a height of 0.3 units to form the main body of the bracket.
main_body = L_bracket_sketch.extrude(0.3)
# Create a new sketch on top of the main body for the top extension with the specified dimensions.
top_extension_sketch = (
    cq.Sketch()
   .segment((0.6, 0), (0.75, 0))
   .segment((0.75, 0), (0.75, 0.15))
   .segment((0.75, 0.15), (0.6, 0.15))
   .segment((0.6, 0.15), (0.6, 0))
   .close()
)
# Extrude the top extension sketch to a height of 0.015 units to form the top part of the bracket.
top_extension = top_extension_sketch.extrude(0.015)
# Combine the main body and the top extension to form the complete L-shaped bracket.
L_bracket = main_body.union(top_extension)
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl").
L_bracket.val().exportStl("MCTS_with_CoT.stl")