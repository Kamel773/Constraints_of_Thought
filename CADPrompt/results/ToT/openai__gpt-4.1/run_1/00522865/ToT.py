import cadquery as cq

# 1. Create the rectangular base
base_length = 1.5
base_width = 1.2
base_height = 0.147638

base = cq.Workplane("XY").box(base_length, base_width, base_height)

# 2. Cut out the center rectangular hollow
hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811

# Position the hollow so the top of the cut aligns with the top of the base
hollow_z = (base_height/2) - (hollow_depth/2)

base = base.cut(
    cq.Workplane("XY")
      .transformed(offset=(0, 0, hollow_z))
      .box(hollow_length, hollow_width, hollow_depth)
)

# 3. Add the second rectangle on top, centered
second_length = 1.25274
second_width = 0.982742
second_height = 0.041339

# Top face of base is at +base_height/2; add half of second_height to get center of second rectangle
second_z = (base_height / 2) + (second_height / 2)

model = base.union(
    cq.Workplane("XY")
      .transformed(offset=(0, 0, second_z))
      .box(second_length, second_width, second_height)
)

# 4. Add the third rectangle on top of the second, at the specified offset
third_length = 0.059055
third_width = 0.11811
third_height = 0.088583

# Offsets from the edges of the second rectangle
third_offset_x = (second_length / 2) - 0.390573 - (third_length / 2)
third_offset_y = (second_width / 2) - 0.314204 - (third_width / 2)

# Z position: top of second rectangle + half of third_height
third_z = second_z + (second_height / 2) + (third_height / 2)

third_rect1 = (
    cq.Workplane("XY")
      .transformed(offset=(third_offset_x, third_offset_y, third_z))
      .box(third_length, third_width, third_height)
)

# 5. Mirror the third rectangle on the opposite side (mirror along X axis)
third_rect2 = (
    cq.Workplane("XY")
      .transformed(offset=(-third_offset_x, third_offset_y, third_z))
      .box(third_length, third_width, third_height)
)

model = model.union(third_rect1).union(third_rect2)

# 6. Translate the whole assembly so the base is centered at Z=0 at half its height
# Currently, the base is centered at Z=0, so center at Z=base_height/2
model = model.translate((0, 0, base_height/2))

# Export as STL
model.val().exportStl("ToT.stl")