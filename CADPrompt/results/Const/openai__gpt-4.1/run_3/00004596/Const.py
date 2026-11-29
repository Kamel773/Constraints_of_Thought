import cadquery as cq

# Parameters
outer_diameter = 0.75
inner_diameter = 0.3125
height = 1.5

# Step 1: Create the outer cylinder
cylinder_outer = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Step 2: Create the inner (hollow) cylinder
cylinder_inner = cq.Workplane("XY").circle(inner_diameter / 2).extrude(height)

# Step 3: The cylinders are already concentric as they are created on the same workplane and origin

# Step 4: Subtract the inner cylinder from the outer to create the hollow cylinder
hollow_cylinder = cylinder_outer.cut(cylinder_inner)

# Step 5: Orient the hollow cylinder horizontally along the X axis
hollow_cylinder = hollow_cylinder.rotate((0,0,0), (0,1,0), 90)

# Export the result
hollow_cylinder.val().exportStl("Const.stl")