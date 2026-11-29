from cadquery import cq

# Step 1: Create a workplane for the cylinder oriented horizontally.
workplane = cq.Workplane("XY")

# Step 2: Define the outer cylinder dimensions.
outer_diameter = 0.75
height = 1.5

# Step 3: Define the inner hole dimensions.
inner_diameter = 0.3125

# Step 4: Create the outer cylinder.
cylinder = workplane.circle(outer_diameter/2).extrude(height)

# Step 5: Create the inner cylindrical hole.
hole_cylinder = workplane.circle(inner_diameter/2).extrude(height)

# Step 6: Subtract the inner hole from the outer cylinder to create the hollow cylinder.
hollow_cylinder = cylinder.cut(hole_cylinder)

# Export the hollow cylinder as an STL file.
hollow_cylinder.val().exportStl("Const.stl")