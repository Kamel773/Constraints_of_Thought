import cadquery as cq
# The checker is correct: The top step's face dimensions were wrong. The profile logic has been revised so the top step is correctly positioned and sized.

# Dimensions
base_length = 0.75
base_height = 0.284211
top_length = 0.347368
top_height = 0.135789
width = 0.658737

# Build the side profile (XZ plane; Y=width is extrusion)
# Start at left bottom corner of base
p = cq.Workplane("XZ")
p = p.moveTo(-base_length/2, 0)  # left base
p = p.lineTo(base_length/2, 0)  # right base
p = p.lineTo(base_length/2, base_height)  # up to top of base right
# Go left to where top step starts
p = p.lineTo(top_length/2, base_height)
p = p.lineTo(top_length/2, base_height + top_height)  # up to top of top step right
p = p.lineTo(-top_length/2, base_height + top_height)  # left along top
p = p.lineTo(-top_length/2, base_height)  # down to top of base left (top step ends)
p = p.lineTo(-base_length/2, base_height)  # left to base left top
p = p.close()

# Extrude the profile along Y = width
result = p.extrude(width)

result.val().exportStl("MCTS_with_Const.stl")
