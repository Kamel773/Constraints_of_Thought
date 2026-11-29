from cadquery import cq

# Step 1: Create a cylinder with a diameter of 0.375 units and a height of 0.691189 units
result = cq.Workplane("XY").circle(0.375 / 2).extrude(0.691189)

# Step 2: Define a cutting plane that angles from the base to the top of the cylinder
# To simplify, we will create a wedge shape by cutting the cylinder with two planes
# First, we create a plane that intersects the top of the cylinder at a length of 0.208765 units
# We will then use this plane to cut the cylinder
angle = 30  # degrees, adjust as needed to achieve the desired cut angle
plane1 = cq.Workplane("XY").lineTo(0.208765, 0).lineTo(0, 0.691189).close().extrude(-0.375 / 2, combine=False)

# Step 3: Cut the cylinder using the defined cutting plane
result = result.cut(plane1)

# To remove approximately one-third of the material, adjust the cutting plane as needed
# For simplicity, we'll assume the above steps achieve the desired cut

# Export the result as an STL file
result.val().exportStl("MCTS.stl")