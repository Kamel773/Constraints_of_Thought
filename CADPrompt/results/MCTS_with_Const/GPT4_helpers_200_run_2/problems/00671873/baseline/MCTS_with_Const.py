import cadquery as cq
# Dimensions
base_length = 0.75
base_height = 0.284211
top_length = 0.347368
top_height = 0.135789
width = 0.658737

# Build the side profile on XY plane (Y=width, X=length, Z=height)
profile = (
    cq.Workplane("XY")
    .moveTo(-base_length/2, 0)
    .lineTo(base_length/2, 0)
    .lineTo(base_length/2, base_height)
    .lineTo(-base_length/2 + (base_length - top_length), base_height)
    .lineTo(-base_length/2 + (base_length - top_length), base_height + top_height)
    .lineTo(-base_length/2 + (base_length - top_length) + top_length, base_height + top_height)
    .lineTo(-base_length/2 + (base_length - top_length) + top_length, base_height)
    .lineTo(-base_length/2, base_height)
    .close()
)

# Extrude the 2D profile along the width to create the solid pedestal
result = profile.extrude(width)

result.val().exportStl("MCTS_with_Const.stl")