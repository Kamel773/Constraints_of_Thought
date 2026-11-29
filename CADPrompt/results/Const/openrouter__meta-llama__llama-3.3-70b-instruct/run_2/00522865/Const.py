from cadquery import cq

# Step 1: Create the base plate
base = cq.Workplane("XY").rect(1.5, 1.2).extrude(0.147638)

# Step 2: Cut out the hollow from the base
hollow = cq.Workplane("XY").rect(0.975, 0.675).extrude(-0.11811)
base = base.cut(hollow)

# Step 3: Add the second rectangle on top of the base
second = cq.Workplane("XY").rect(1.25274, 0.982742).extrude(0.041339)
base = base.union(second)

# Step 4: Add the third rectangle on top of the second rectangle
third = cq.Workplane("XY").rect(0.059055, 0.11811).extrude(0.088583)
third = third.translate((0.390573 - 0.059055/2, 0.314204 - 0.11811/2, 0.041339))
base = base.union(third)

# Step 5: Mirror the third rectangle on the opposite side of the second rectangle
mirrored_third = third.mirror("XY", (0, 0, 0))
mirrored_third = mirrored_third.translate((0, -2*0.314204, 0))
base = base.union(mirrored_third)

# Step 6: Translate the entire assembly to center the base vertically
base = base.translate((0, 0, -0.073819))

# Export the result as an STL file
base.val().exportStl("Const.stl")