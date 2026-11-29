import cadquery as cq; 
# Create a side profile of the pedestal using two connected rectangles.
base_rect = cq.Workplane('XY').rect(0.75, 0.658737).extrude(0.284211)
second_step_rect = base_rect.faces('<Z').workplane().rect(0.347368, 0.658737).extrude(0.135789)
# Combine the two rectangles to form the side profile.
profile = base_rect.union(second_step_rect)
# Extrude the side profile to create the 3D model of the two-step pedestal.
pedestal = profile.faces('<Z').workplane().rect(0.75, 0.658737).extrude(0.420000)
# Add fillets to the edges of the pedestal to smooth out the corners.
pedestal = pedestal.fillet(0.01)
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl").
pedestal.val().exportStl("MCTS_with_CoT.stl")