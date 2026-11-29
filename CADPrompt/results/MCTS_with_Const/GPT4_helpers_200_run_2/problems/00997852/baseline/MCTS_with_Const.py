import cadquery as cq
# Create the base rectangle
base_length = 1.5
base_width = 0.153061
base_height = 0.918367
upper_length = 1.43878
upper_width = 0.841837
upper_height = 0.229592
# Start with the base
result = cq.Workplane('XY').box(base_length, base_width, base_height)
# Calculate the Z position for the upper tier: top of base is at base_height/2 above the XY plane
upper_tier_z = base_height/2
# On top of the base, center the upper tier
result = result.workplane(offset=upper_tier_z).center(0, 0).rect(upper_length, upper_width).extrude(upper_height)
result.val().exportStl("MCTS_with_Const.stl")