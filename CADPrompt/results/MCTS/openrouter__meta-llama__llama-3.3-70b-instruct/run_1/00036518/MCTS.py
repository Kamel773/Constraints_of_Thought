from cadquery import cq

# Step 1: Create a cylinder with a diameter of 0.375 units and a height of 0.691189 units
result = cq.Workplane("XY").cylinder(0.375 / 2, 0.691189)

# Step 2: Define the cutting plane by creating a sketch with points that transition from the base to the top of the cylinder
# The points for the cutting plane are defined based on the cylinder's dimensions and the desired angle of the cut
# For simplicity, we will use the CadQuery API to create a polygon that represents the cutting plane
# This polygon will be used to slice the cylinder
result = result.faces("<Z").workplane().rect(0.208765, 0.375, centered=True).extrude(0.691189)

# Step 3: Slice the cylinder using the defined cutting plane to remove approximately one-third of the material
# To achieve the angled cut, we will use the CadQuery 'split' method to divide the cylinder into two parts along the cutting plane
# Then, we will select the part that represents the sliced cylinder
result = result.split(result.faces("<Z").workplane().rect(0.208765, 0.375, centered=True).extrude(0.691189))

# Adjust the final object for proper orientation and positioning
result = result.val().exportStl("MCTS.stl")