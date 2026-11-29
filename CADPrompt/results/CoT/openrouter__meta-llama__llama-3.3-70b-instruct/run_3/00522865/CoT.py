from cadquery import cq

# Step 1: Create the base
base = cq.Workplane("XY").rect(1.5, 1.2).extrude(0.147638)

# Step 2: Cut out the hollow
base = base.faces("+Z").rect(0.975, 0.675).extrude(-0.11811)

# Step 3: Add the second rectangle
second_rect = cq.Workplane("XY").rect(1.25274, 0.982742).extrude(0.041339)
assembly = base.union(second_rect)

# Step 4: Add the third rectangle
third_rect = cq.Workplane("XY").rect(0.059055, 0.11811).extrude(0.088583)
third_rect = third_rect.translate((0.390573 - 0.62637, 0.314204 - 0.491371, 0.189))
assembly = assembly.union(third_rect)

# Step 5: Mirror the third rectangle
third_rect_mirrored = third_rect.mirror(cq.Vector(1, 0, 0), (0, 0, 0))
assembly = assembly.union(third_rect_mirrored)

# Step 6: Translate the assembly
assembly = assembly.translate((0, 0, -0.073819))

# Save the output
result = assembly.val().exportStl("CoT.stl")