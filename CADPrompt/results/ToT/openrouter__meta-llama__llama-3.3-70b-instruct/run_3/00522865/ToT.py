from cadquery import cq

cq = cq
# Create a rectangular base
base = (cq.Workplane("XY").rect(1.5, 1.2).extrude(0.147638))

# Cut out a rectangular hollow from the base
hollow = (cq.Workplane("XY").rect(0.975, 0.675).extrude(0.11811))
base = base.cut(hollow)

# Add a second rectangle on top of the base
second_rect = (cq.Workplane("XY").rect(1.25274, 0.982742).extrude(0.041339))
base = base.union(second_rect)

# Add a third rectangle on top of the second rectangle
third_rect = (cq.Workplane("XY").rect(0.059055, 0.11811).extrude(0.088583))
third_rect = third_rect.translate((0.390573 - 0.62637, 0.314204 - 0.491371, 0.041339 + 0.088583))
base = base.union(third_rect)

# Mirror the third rectangle
third_rect_mirrored = third_rect.mirror("XY", (0, 0, 0))
base = base.union(third_rect_mirrored)

# Translate the entire assembly
base = base.translate((0, 0, -0.073819))

# Export the result as an STL file
result = base.val().exportStl("ToT.stl")