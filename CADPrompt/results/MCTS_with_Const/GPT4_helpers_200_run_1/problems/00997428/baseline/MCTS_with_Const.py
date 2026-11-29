import cadquery as cq

# Parameters
outer_dia = 0.503822
inner_dia = 0.426316
height = 0.75
hollow_depth = 0.710526
rod_dia = 0.05921
rod_len = 0.631579
margin_from_top = 0.049342

# Create the outer cylinder (bucket body)
result = cq.Workplane('XY').circle(outer_dia / 2).extrude(height)

# Hollow the cylinder by cutting a concentric inner cylinder from the top, stopping short of the bottom
result = result.faces('>Z').workplane().circle(inner_dia / 2).cutBlind(-hollow_depth)

# Determine the height (Z) at which to place the rod
rod_z = height - margin_from_top

# Create the handle rod, centered on the bucket, aligned along X, passing through Y axis
rod = (
    cq.Workplane('YZ')
    .workplane(offset=rod_z)
    .center(0, 0)
    .circle(rod_dia / 2)
    .extrude(rod_len, both=True)
)

# Combine the rod with the bucket
result = result.union(rod)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")