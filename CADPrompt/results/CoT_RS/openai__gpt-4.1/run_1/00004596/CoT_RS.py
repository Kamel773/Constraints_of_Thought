import cadquery as cq

# Step 1: Define dimensions
outer_diameter = 0.75
inner_diameter = 0.3125
length = 1.5

# Step 2: Create the outer cylinder (standing vertically at first)
outer_cyl = cq.Workplane("XY").circle(outer_diameter / 2).extrude(length)

# Step 3: Hollow out the inside by cutting the inner cylinder
# FIX: Create the inner cylinder as a solid, not as a cut into the original (so we can subtract it)
inner_cyl = cq.Workplane("XY").circle(inner_diameter / 2).extrude(length)

# Step 4: Subtract the inner hole from the outer cylinder
result = outer_cyl.cut(inner_cyl)

# Step 5: Rotate the cylinder to be horizontal (along X axis)
horizontal_cyl = result.rotate((0,0,0), (0,1,0), 90)

# Step 6: Export to STL
horizontal_cyl.val().exportStl("CoT_RS.stl")