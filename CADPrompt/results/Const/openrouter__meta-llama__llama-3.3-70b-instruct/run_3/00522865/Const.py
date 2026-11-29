from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
base = cq.Workplane("XY").rect(1.5, 1.2).extrude(0.147638)

# Step 2: Cut out a rectangular hollow from the base.
hollow = cq.Workplane("XY").rect(0.975, 0.675).extrude(-0.11811)
base = base.cut(hollow)

# Step 3: Add a second rectangle on top of the base, centered.
second = cq.Workplane("XY").rect(1.25274, 0.982742).extrude(0.041339)
base = base.union(second)

# Step 4: Place a third rectangle on top of the second rectangle, offset from its center.
third = cq.Workplane("XY").rect(0.059055, 0.11811).extrude(0.088583)
third = third.translate((0.390573, 0.314204, 0.041339))
base = base.union(third)

# Step 5: Mirror the third rectangle to the opposite side of the second rectangle.
mirrored_third = third.mirror("XY", (0, 0, 0))
mirrored_third = mirrored_third.translate((-0.781146, 0, 0))
base = base.union(mirrored_third)

# Step 6: Translate the entire assembly to center the base vertically at its half height.
assembly = base.translate((0, 0, -0.073819))

# Export the assembly as an STL file.
assembly.val().exportStl("Const.stl")