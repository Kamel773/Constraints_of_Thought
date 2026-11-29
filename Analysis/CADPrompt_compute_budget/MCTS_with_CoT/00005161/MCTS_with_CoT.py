import cadquery as cq

# Dimensions
base_diameter = 0.38527
base_height = 0.256849
second_diameter = 0.256849
second_height = 0.493151

# Step 1: Create the primary base cylinder at the origin
base_cyl = cq.Workplane('XY').circle(base_diameter / 2).extrude(base_height)

# Step 2: Create the second cylinder, its base coincident and centered with the base of the first
second_cyl = cq.Workplane('XY').circle(second_diameter / 2).extrude(second_height)

# Step 3: Combine the two cylinders
result = base_cyl.union(second_cyl)

# Step 4: Export the final solid as STL
result.val().exportStl("MCTS_with_CoT.stl")