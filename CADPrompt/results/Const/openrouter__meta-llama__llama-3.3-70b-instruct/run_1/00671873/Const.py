from cadquery import cq

# Step 1: Create the base rectangle of the pedestal
base = cq.Workplane("XY").rect(0.75, 0.658737).extrude(0.284211)

# Step 2: Create the second step rectangle on top of the base
second_step = cq.Workplane("XY").rect(0.347368, 0.658737).extrude(0.135789)

# Position the second step on top of the base
second_step = second_step.translate((0.201316, 0, 0.284211))

# Step 3: Combine the two rectangles to form the side profile of the pedestal
profile = base.union(second_step)

# Step 4: Extrude the side profile to create the 3D model of the pedestal
pedestal = profile

# Export the 3D model as an STL file
pedestal.val().exportStl("Const.stl")