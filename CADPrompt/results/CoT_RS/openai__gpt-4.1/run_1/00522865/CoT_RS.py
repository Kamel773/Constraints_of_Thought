import cadquery as cq

# Step 1: Create the base
base_length = 1.5
base_width = 1.2
base_height = 0.147638
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Step 2: Cut out the central hollow
hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811
# The hollow's Z position: starts at top of base, goes down by hollow_depth
hollow = (
    cq.Workplane("XY")
    .workplane(offset=(base_height/2 - hollow_depth/2))
    .box(hollow_length, hollow_width, hollow_depth)
)
base = base.cut(hollow)

# Step 3: Add the second rectangle on top, centered
rect2_length = 1.25274
rect2_width = 0.982742
rect2_height = 0.041339
rect2_z = base_height/2 + rect2_height/2
second_rect = (
    cq.Workplane("XY")
    .workplane(offset=rect2_z)
    .box(rect2_length, rect2_width, rect2_height)
)
assembly = base.union(second_rect)

# Step 4: Third rectangle on top of second, at specified offset from edges
rect3_length = 0.059055
rect3_width = 0.11811
rect3_height = 0.088583
# Calculate offsets from center of second rectangle
# X: half of (rect2_length - rect3_length) - 0.390573 from end
# Y: half of (rect2_width - rect3_width) - 0.314204 from side
x_offset = (rect2_length/2) - 0.390573 - (rect3_length/2)
y_offset = (rect2_width/2) - 0.314204 - (rect3_width/2)
rect3_z = rect2_z + rect2_height/2 + rect3_height/2
third_rect = (
    cq.Workplane("XY")
    .workplane(offset=rect3_z)
    .center(x_offset, y_offset)
    .box(rect3_length, rect3_width, rect3_height)
)
assembly = assembly.union(third_rect)

# Step 5: Mirror the third rectangle to the opposite side along X (length)
third_rect_mirror = (
    cq.Workplane("XY")
    .workplane(offset=rect3_z)
    .center(-x_offset, y_offset)
    .box(rect3_length, rect3_width, rect3_height)
)
assembly = assembly.union(third_rect_mirror)

# Step 6: Translate assembly so base is centered vertically at its half height
# The base is currently centered at Z=0. To center its mid-plane at Z=0, no translation needed.
# (If needed, use: .translate((0,0,base_height/2)))

assembly.val().exportStl("CoT_RS.stl")
