import cadquery as cq
base_length = 0.75
base_height = 0.284211
top_length = 0.347368
top_height = 0.135789
width = 0.658737
# Start profile at base front left corner
profile = (
    cq.Workplane("XY")
    .moveTo(-base_length/2, 0)
    .lineTo(base_length/2, 0)
    .lineTo(base_length/2, base_height)
    .lineTo(-top_length/2 + top_length, base_height)
    .lineTo(-top_length/2 + top_length, base_height + top_height)
    .lineTo(-top_length/2, base_height + top_height)
    .lineTo(-top_length/2, base_height)
    .lineTo(-base_length/2, base_height)
    .close()
)
result = profile.extrude(width)
result.val().exportStl("MCTS_with_Const.stl")