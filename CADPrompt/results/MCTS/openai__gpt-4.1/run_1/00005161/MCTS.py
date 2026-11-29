import cadquery as cq

# First cylinder parameters
base_diameter = 0.38527
base_height = 0.256849

# Second cylinder parameters
second_diameter = 0.256849
second_height = 0.493151

# Create the first (larger, lower) cylinder
cyl1 = cq.Workplane("XY").circle(base_diameter / 2).extrude(base_height)

# Create the second (smaller, taller) cylinder, positioned so its base is concentric with the base of the first cylinder
# Since both are centered, we can just create the second cylinder and add it to the first
cyl2 = cq.Workplane("XY").circle(second_diameter / 2).extrude(second_height)

# Combine the two cylinders: position both at Z=0, so their bases are coincident
result = cyl1.union(cyl2)

# Export the result as STL
result.val().exportStl("MCTS.stl")