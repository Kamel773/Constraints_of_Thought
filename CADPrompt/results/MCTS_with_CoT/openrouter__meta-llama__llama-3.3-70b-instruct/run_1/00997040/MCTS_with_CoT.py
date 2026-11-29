import cadquery as cq
# Create a new workplane
wp = cq.Workplane('XY')
# Sketch the thin rectangle
rect = wp.rect(0.75, 0.0018).extrude(0.84)
# Sketch the first square
square1 = wp.rect(0.021, 0.021).translate((0.375, 0)).extrude(0.84)
# Sketch the second square
square2 = wp.rect(0.0192, 0.0192).translate((0.375, 0.021)).extrude(0.84)
# Combine the sketches into a single compound
profile = rect.union(square1).union(square2)
# Export the final solid as an STL file
profile.val().exportStl("MCTS_with_CoT.stl")