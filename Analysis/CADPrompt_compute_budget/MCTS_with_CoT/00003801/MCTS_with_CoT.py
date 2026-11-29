import cadquery as cq

# Step 1: Create a solid cylinder with a diameter of 1.5 units and a height of 0.09494 units
outer_diameter = 1.5
cylinder_height = 0.09494
result = cq.Workplane("XY").circle(outer_diameter / 2).extrude(cylinder_height)

# Step 2: Cut a central hole through the cylinder with a diameter of 0.93038 units and the same height as the cylinder
hole_diameter = 0.93038
result = result.faces(">Z").workplane().hole(hole_diameter, cylinder_height)

# Step 3: Review - Dimensions and features are as specified
# Step 4: No further modeling actions required

result.val().exportStl("MCTS_with_CoT.stl")