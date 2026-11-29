import cadquery as cq

# Parameters
outer_diameter = 0.503822
outer_radius = outer_diameter / 2
height = 0.75
inner_diameter = 0.426316
inner_radius = inner_diameter / 2
hollow_height = 0.710526
rod_diameter = 0.05921
rod_radius = rod_diameter / 2
rod_length = 0.631579
rod_top_margin = 0.049342

# 1. Create outer cylinder (bucket body)
result = cq.Workplane('XY').circle(outer_radius).extrude(height)

# 2. Hollow the cylinder from the top, not all the way through
result = result.faces('>Z').workplane().circle(inner_radius).cutBlind(-hollow_height)

# 3. Create the horizontal rod
rod_y = 0  # Centered in Y
rod_z = height - rod_top_margin  # Distance from bottom up
rod = (
    cq.Workplane('YZ')
    .workplane(offset=rod_z)
    .center(0, 0)
    .circle(rod_radius)
    .extrude(rod_length, both=True)
)
# The rod should pass through the center of the bucket and protrude from both sides

# 4. Combine bucket and rod
final = result.union(rod)

# 5. Export the final solid
final.val().exportStl("MCTS_with_CoT.stl")