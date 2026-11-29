import cadquery as cq

# Dimensions
base_length = 1.5
base_width = 1.2
base_height = 0.147638

hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811

second_length = 1.25274
second_width = 0.982742
second_height = 0.041339

third_length = 0.059055
third_width = 0.11811
third_height = 0.088583

# Offsets for third rectangle (from edge of second rectangle)
offset_x = 0.390573  # from end (length side) of second rectangle
offset_y = 0.314204  # from side (width side) of second rectangle

# Create base
result = cq.Workplane("XY").box(base_length, base_width, base_height)

# Cut out hollow from base (centered)
hollow = (
    cq.Workplane("XY")
    .box(hollow_length, hollow_width, hollow_depth)
    .translate((0, 0, (hollow_depth - base_height)/2))
)
result = result.cut(hollow)

# Add second rectangle (centered on top of base)
second_z = (base_height + second_height) / 2
result = result.union(
    cq.Workplane("XY").box(second_length, second_width, second_height).translate((0,0,second_z))
)

# Add third rectangle (on top of second rectangle, at specified offset)
third_z = base_height + second_height + third_height/2
third_x = -second_length/2 + offset_x + third_length/2
third_y = -second_width/2 + offset_y + third_width/2
third1 = cq.Workplane("XY").box(third_length, third_width, third_height).translate((third_x, third_y, third_z))
result = result.union(third1)

# Mirror third rectangle to opposite side (along X axis)
third2_x = second_length/2 - offset_x - third_length/2
third2 = cq.Workplane("XY").box(third_length, third_width, third_height).translate((third2_x, third_y, third_z))
result = result.union(third2)

# Translate entire assembly so that base is centered vertically at its half height
translate_z = base_height/2
result = result.translate((0,0,translate_z))

# Export as STL
result.val().exportStl("ToT.stl")