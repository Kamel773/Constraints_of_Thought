# Import the CadQuery library
from cadquery import cq

# Step 1: Create a rectangular base
base = cq.Workplane("XY").rect(1.5, 1.2).extrude(0.147638)

# Step 2: Cut out a rectangular hollow from the base
cut_out = base.faces("+Z").workplane().rect(0.975, 0.675).extrude(-0.11811)
base = base.cut(cut_out)

# Step 3: Add a second rectangle on top of the base
second_rect = cq.Workplane("XY").rect(1.25274, 0.982742).extrude(0.041339)
base = base.union(second_rect.translate((0, 0,0.147638)))

# Step 4: Add a third rectangle on top of the second rectangle
third_rect = cq.Workplane("XY").rect(0.059055, 0.11811).extrude(0.088583)
base = base.union(third_rect.translate((0.390573 - 0.62637, 0.314204 - 0.491371, 0.147638 +0.041339)))

# Step 5: Mirror the third rectangle on the opposite side of the second rectangle
third_rect_mirrored = third_rect.mirror("XY", (0, 0, 0))
base = base.union(third_rect_mirrored.translate((-0.390573 + 0.62637, 0.314204 - 0.491371, 0.147638 +0.041339)))

# Step 6: Translate the entire assembly so that the base is centered vertically at its half height
base = base.translate((0, 0, -0.073819))

# Export the final assembly as an STL file
result = base.val().exportStl("CoT_RS.stl")