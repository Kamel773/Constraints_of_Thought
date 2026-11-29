import cadquery as cq
# Create a rectangular base with the specified dimensions
result = cq.Workplane('XY').rect(1.5, 0.004152).extrude(0.720946)
# Filleting the edges along the length of the rectangular base
result = result.edges('#Z and >X').fillet(0.077855)
# Export the final solid without refining the edges again to avoid the BRep_API error
result.val().exportStl("MCTS_with_CoT.stl")