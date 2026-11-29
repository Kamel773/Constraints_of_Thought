import cadquery as cq
# Create a new workplane to draw the side profile of the pedestal
workplane = cq.Workplane('XY')
# Define the base rectangle of the pedestal
base_rect = workplane.rect(0.75, 0.658737).extrude(0.284211)
# Define the smaller rectangle for the second step on top of the base rectangle
second_step_rect = workplane.rect(0.347368, 0.658737).extrude(0.135789)
# Position the second step rectangle on top of the base rectangle
assembly = base_rect.union(second_step_rect.translate((0, 0, 0.284211)))
# Extrude the side profile to create the 3D model of the two-step pedestal
result = assembly
# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")