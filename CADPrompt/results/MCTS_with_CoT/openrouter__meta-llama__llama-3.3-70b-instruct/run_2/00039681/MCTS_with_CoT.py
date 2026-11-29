import cadquery as cq
# Sketch a cross-section representing the pipe with the smaller hole diameter.
result = (cq.Workplane("XY")
           .circle(0.1660715).extrude(0.242143)
           .faces("<Z").workplane()
           .circle(0.3642855).extrude(0.321568))
# Sketch the cross-section for the second half of the pipe with the larger hole diameter at the end of the first half of the pipe.
# Extrude the sketched cross-section of the larger hole diameter to a height of 0.321568 units
result = result.val()
result.exportStl("MCTS_with_CoT.stl")