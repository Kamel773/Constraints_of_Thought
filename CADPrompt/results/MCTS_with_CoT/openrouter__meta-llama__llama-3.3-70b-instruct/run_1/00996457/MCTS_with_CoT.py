import cadquery as cq
# Create a sketch of two overlapping circles
result = (cq.Workplane('XY')
           .circle(0.489821).translate((0.130154, 0))
           .circle(0.489821).translate((-0.130154, 0))
           .circle(0.319623).translate((0.130154, 0))
           .circle(0.319623).translate((-0.130154, 0))
           .extrude(0.006808)
           )
# Create a hole in the 3D object by subtracting the smaller circles' extrusions from the larger circles' extrusion
result = (result.faces('>Z').workplane()
           .circle(0.319623).translate((0.130154, 0)).extrude(-0.006808)
           .faces('>Z').workplane()
           .circle(0.319623).translate((-0.130154, 0)).extrude(-0.006808)
           )
# Export the final solid using .val().exportStl()
result.val().exportStl("MCTS_with_CoT.stl")