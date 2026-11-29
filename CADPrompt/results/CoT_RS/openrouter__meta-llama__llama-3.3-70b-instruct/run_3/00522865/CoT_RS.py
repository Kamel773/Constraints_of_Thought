from cadquery import cq

# Step 1: Create the rectangular base
base = cq.Workplane("XY").rect(1.5, 1.2).extrude(0.147638)

# Step 2: Cut out the rectangular hollow from the base
base = base.faces("+Z").rect(0.975, 0.675).extrude(-0.11811)
base = base.faces("-Z").fillet(0.01)

# Step 3: Add the second rectangle on top of the base
second_rect = cq.Workplane("XY").rect(1.25274, 0.982742).extrude(0.041339)
base = base.union(second_rect)

# Step 4: Add the third rectangle on top of the second rectangle
third_rect = cq.Workplane("XY").rect(0.059055, 0.11811).extrude(0.088583)
third_rect = third_rect.translate((0.390573, 0.314204, 0.041339 + 0.088583))
base = base.union(third_rect)

# Step 5: Mirror the third rectangle on the opposite side of the second rectangle
third_rect_mirrored = third_rect.mirror("XY", (0, 0, 0))
third_rect_mirrored = third_rect_mirrored.translate((0, -0.628408, 0))
base = base.union(third_rect_mirrored)

# Step 6: Translate the entire assembly so that the base is centered vertically at its half height
base = base.translate((0, 0, -0.073819))

# Export the model as STL
result = base.val().exportStl("CoT_RS.stl")