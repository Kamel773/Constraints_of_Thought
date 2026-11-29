import cadquery as cq
# Create the surface of the table
table_surface = cq.Workplane('XY').rect(1.5, 0.32143).extrude(0.064286)
# Create two legs for the table
leg = cq.Workplane('XY').rect(0.064286, 0.32143).extrude(0.47129)
# Position one leg on the left side and the other on the right side of the table
left_leg = leg.translate((0.5 - 1.5/3, 0, 0))
right_leg = leg.translate((0.5 + 1.5/3, 0, 0))
# Combine the table surface and the legs
result = table_surface.union(left_leg).union(right_leg)
# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")