import cadquery as cq

# Step 1: Create the rectangular base
base_length = 1.5
base_width = 1.2
base_height = 0.147638

base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Step 2: Cut centered rectangular hollow from the top face of the base
hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811

# The top face of the base is at z = base_height / 2, so hollow should start just below it
hollow = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=base_height/2 - hollow_depth/2)
    .rect(hollow_length, hollow_width)
    .extrude(-hollow_depth, combine=False)
)

base = base.cut(hollow)

# Step 3: Add a second rectangle (top_rect) on top of the base, centered
second_length = 1.25274
second_width = 0.982742
second_height = 0.041339

top_rect = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=base_height/2 + second_height/2)
    .box(second_length, second_width, second_height)
)

assembly = base.union(top_rect)

# Step 4: Place a third rectangle (small_rect) on top of the second rectangle, offset from one end and side
small_length = 0.059055
small_width = 0.11811
small_height = 0.088583
x_offset = 0.390573
y_offset = 0.314204
# The top face of the second rectangle is at z = base_height/2 + second_height/2 + second_height/2 = base_height/2 + second_height
small_rect_z = base_height/2 + second_height + small_height/2
# Second rectangle is centered at (0,0), so its corners are at ±second_length/2, ±second_width/2
small_rect_x = -second_length/2 + x_offset + small_length/2
small_rect_y = -second_width/2 + y_offset + small_width/2

small_rect = (
    cq.Workplane("XY")
    .center(small_rect_x, small_rect_y)
    .workplane(offset=small_rect_z)
    .box(small_length, small_width, small_height)
)

# Step 5: Mirror the third rectangle to the opposite side (about Y-axis of top_rect)
mirrored_small_rect_x = second_length/2 - x_offset - small_length/2
mirrored_small_rect_y = small_rect_y  # same y-offset
mirrored_small_rect = (
    cq.Workplane("XY")
    .center(mirrored_small_rect_x, mirrored_small_rect_y)
    .workplane(offset=small_rect_z)
    .box(small_length, small_width, small_height)
)

assembly = assembly.union(small_rect).union(mirrored_small_rect)

# Step 6: Translate so that the base is centered vertically at its half height
# After all previous operations, the base is centered at z=0, with bottom at -base_height/2, so shift everything up by base_height/2
final = assembly.translate((0, 0, base_height/2))

# Export to STL
final.val().exportStl("Const.stl")