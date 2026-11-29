import cadquery as cq
# Create the base
base = cq.Workplane("XY").rect(1.5, 1.2).extrude(0.147638)

# Cut out the hollow
hollow = base.faces("+Z").fillet(0.1).rect(0.975, 0.675).extrude(-0.11811)
base = base.cut(hollow)

# Add the second rectangle
second_rect = cq.Workplane("XY").rect(1.25274, 0.982742).extrude(0.041339)
base = base.union(second_rect.translate((0.12358, 0.108629, 0.147638)))

# Add the third rectangle
third_rect = cq.Workplane("XY").rect(0.059055, 0.11811).extrude(0.088583)
base = base.union(third_rect.translate((0.390573 - 0.62637, 0.314204 - 0.491371, 0.041339 + 0.088583)))

# Mirror the third rectangle
third_rect_mirrored = third_rect.mirror("XY", (0, 0, 0))
base = base.union(third_rect_mirrored.translate((0.390573 - 0.62637, -(0.314204 - 0.491371), 0.041339 + 0.088583)))

# Translate the assembly
result = base.translate((0, 0, -0.073819))
result.val().exportStl("MCTS_with_Const.stl")