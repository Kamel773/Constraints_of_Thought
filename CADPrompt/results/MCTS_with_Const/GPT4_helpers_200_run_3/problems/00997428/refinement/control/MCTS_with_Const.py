import cadquery as cq

# Parameters
outer_diameter = 0.503822
inner_diameter = 0.426316
cyl_height = 0.75
hollow_depth = 0.710526
rod_diameter = 0.05921
rod_length = 0.631579
rod_top_margin = 0.049342

# Step 1: Outer cylinder (bucket body)
result = cq.Workplane('XY').circle(outer_diameter / 2).extrude(cyl_height)

# Step 2: Hollow out the inside, leaving a solid bottom
result = result.faces('>Z').workplane().circle(inner_diameter / 2).cutBlind(-hollow_depth)

# Step 3: Add horizontal rod near top, passing through bucket sides
# The rod axis is along X, so we build on 'YZ'
# Place the rod so its center is rod_top_margin below the top edge
rod_center_z = cyl_height - rod_top_margin - rod_diameter / 2
rod = (
    cq.Workplane('YZ')
    .center(0, rod_center_z)
    .circle(rod_diameter / 2)
    .extrude(rod_length/2, both=True)
)

result = result.union(rod)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
