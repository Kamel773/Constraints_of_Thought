from cadquery import cq

cq = cq

# Step 1: Create the base
base = cq.Workplane("XY").rect(1.5, 1.2).extrude(0.147638)

# Step 2: Cut out the hollow
hollow = base.faces("+Z").workplane().rect(0.975, 0.675).extrude(-0.11811)
base = base.cut(hollow)

# Step 3: Add the second rectangle
second_rect = base.faces("+Z").workplane().rect(1.25274, 0.982742).extrude(0.041339)
base = base.union(second_rect)

# Step 4: Add the third rectangle
third_rect = base.faces("+Z").workplane().rect(0.059055, 0.11811).extrude(0.088583)
third_rect = third_rect.translate((0.390573 - 0.5 * 1.25274, 0.314204 - 0.5 * 0.982742, 0.041339))
base = base.union(third_rect)

# Step 5: Mirror the third rectangle
third_rect_mirrored = third_rect.mirror("XY", (0, 0, 0))
third_rect_mirrored = third_rect_mirrored.translate((0, -2 * (0.314204 - 0.5 * 0.982742), 0))
base = base.union(third_rect_mirrored)

# Step 6: Translate the assembly
base = base.translate((0, 0, -0.5 * 0.147638))

# Export the result
result = base.val()
result.exportStl("ToT.stl")