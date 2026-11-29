
from cadquery import cq

# Step 1: Create a rectangular base
base = cq.Workplane('XY').rect(1.5, 1.2).extrude(0.147638)

# Step 2: Cut out a rectangular hollow from the base
base = base.faces('<Z').workplane().rect(0.975, 0.675).extrude(-0.11811)

# Step 3: Add a second rectangle on top of the base
second_rect = base.faces('>Z').workplane().rect(1.25274, 0.982742).extrude(0.041339)

# Step 4: Add a third rectangle on top of the second rectangle
third_rect = second_rect.faces('>Z').workplane().rect(0.059055, 0.11811).extrude(0.088583).translate((0.390573 - 0.62637, 0.314204 - 0.491371, 0))

# Step 5: Mirror the third rectangle
third_rect_mirrored = third_rect.mirror('XY', (0, 0))

# Step 6: Combine all the parts and translate the assembly
assembly = base.union(second_rect).union(third_rect).union(third_rect_mirrored).translate((0, 0, -0.073819))

# Export the assembly as STL
assembly.val().exportStl('CoT_RS.stl')
