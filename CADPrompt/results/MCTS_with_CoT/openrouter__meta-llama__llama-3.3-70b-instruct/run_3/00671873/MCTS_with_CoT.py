import cadquery as cq
# Create a new workplane
wp = cq.Workplane('XY')
# Define the base rectangle
base_rect = wp.rect(0.75, 0.658737).extrude(0.284211)
# Define the second step rectangle
second_step_rect = wp.rect(0.347368, 0.658737).extrude(0.135789)
# Translate the second step to the top of the base
second_step_rect = second_step_rect.translate((0, 0, 0.284211))
# Combine the two steps
pedestal = base_rect.union(second_step_rect)
# Add fillets to the edges
pedestal = pedestal.fillet(0.01)
# Export the solid
pedestal.val().exportStl("MCTS_with_CoT.stl")