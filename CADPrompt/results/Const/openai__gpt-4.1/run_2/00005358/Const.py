import cadquery as cq

# Parameters
outer_diameter = 1.5
inner_diameter = 1.45232
height = 0.01463

# Step 1: Create the outer cylinder (the full ring shape)
outer_cylinder = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Step 2: Create the inner cylinder (the hole)
inner_cylinder = cq.Workplane("XY").circle(inner_diameter / 2).extrude(height)

# Step 3: Subtract the inner cylinder from the outer to make a ring
ring = outer_cylinder.cut(inner_cylinder)

# Export the solid as STL
ring.val().exportStl("Const.stl")