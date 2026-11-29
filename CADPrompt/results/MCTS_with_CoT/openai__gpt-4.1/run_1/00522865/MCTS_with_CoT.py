import cadquery as cq
# Base parameters
base_length = 1.5
base_width = 1.2
base_height = 0.147638
# Hollow cutout parameters
hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811
# Second rectangle (platform) parameters
platform_length = 1.25274
platform_width = 0.982742
platform_height = 0.041339
# Third rectangle (feature) parameters
feature_length = 0.059055
feature_width = 0.11811
feature_height = 0.088583
# Feature offsets from platform edges
feature_offset_end = 0.390573
feature_offset_side = 0.314204
# Step 1: Create the base
result = cq.Workplane('XY').box(base_length, base_width, base_height)
# Step 2: Cut the centered hollow
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').rect(hollow_length, hollow_width).cutBlind(-hollow_depth)
# Step 3: Add the second (platform) rectangle on top of the base
platform_z = base_height / 2 + platform_height / 2
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').rect(platform_length, platform_width).extrude(platform_height)
# Step 4: Place the first third rectangle (feature) on top of the platform, using the offsets from the platform edge
# Calculate platform top face origin relative to model center
platform_top_z = base_height + platform_height / 2
# Calculate feature X,Y positions relative to platform center
feature_x = (platform_length / 2) - feature_offset_end - (feature_length / 2)
feature_y = (platform_width / 2) - feature_offset_side - (feature_width / 2)
# Add first feature
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').transformed(offset=(feature_x, feature_y, 0)).rect(feature_length, feature_width).extrude(feature_height)
# Step 5: Mirror the third rectangle (feature) to the opposite side along Y
result = result.faces('>Z[-2]').workplane(centerOption='CenterOfBoundBox').transformed(offset=(feature_x, -feature_y, 0)).rect(feature_length, feature_width).extrude(feature_height)
# Step 6: Translate the entire assembly so the base is centered vertically at its half height
model_total_height = base_height + platform_height + feature_height
# The bottom of the base is currently at z=-(base_height/2). We want the base centered at z=0.
# So, shift the model by -(model_total_height/2) + (base_height/2)
vertical_shift = -(model_total_height / 2) + (base_height / 2)
result = result.translate((0, 0, vertical_shift))
# Export to STL
result.val().exportStl("MCTS_with_CoT.stl")