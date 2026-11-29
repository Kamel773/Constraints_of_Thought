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

# Step 3: Verify outer diameter (implicitly, since no shrinkage occurs)
# (No code needed; construction method ensures this)

# Step 4: Add horizontal rod near top, passing through bucket sides
# Calculate the Z position for the rod's center
rod_z = cyl_height - rod_top_margin - rod_diameter / 2

# Add the rod
result = result.union(
    cq.Workplane('YZ')
    .center(0, rod_z)
    .circle(rod_diameter / 2)
    .extrude(rod_length, both=True)
)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")