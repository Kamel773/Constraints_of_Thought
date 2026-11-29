import cadquery as cq

# Dimensions
block_length = 0.5
block_width = 0.5
block_height = 0.633333
cyl_diameter = 0.316667
cyl_height = 0.116667
cavity_length = 0.411666
cavity_width = 0.411666
cavity_depth = 0.533333
cavity_floor = 0.05  # The floor thickness left beneath the cavity

# 1. Create the rectangular block
result = (
    cq.Workplane('XY')
    .box(block_length, block_width, block_height, centered=(True, True, False))
)

# 2. Add the top cylinder, centered on the top face of the block
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# 3. Cut the centered rectangular cavity from the bottom, leaving a floor of 0.05 units
# The cavity starts 0.05 units above the bottom, and cuts upward into the block by cavity_depth
result = (
    result.faces('<Z')
    .workplane(centerOption='CenterOfBoundBox')
    .rect(cavity_length, cavity_width)
    .extrude(cavity_depth)
)

# 4. Translate the model so the base of the rectangle is on the ground plane
# Because box was built with centered Z=False, its base is already on Z=0
# No additional translation needed

# Export as STL
result.val().exportStl("MCTS.stl")