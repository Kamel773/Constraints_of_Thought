import cadquery as cq

# Base dimensions
base_length = 1.5
base_width = 1.2
base_height = 0.147638

# Hollow cutout dimensions (centered)
hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811

# Second rectangle (on top of base)
sec_length = 1.25274
sec_width = 0.982742
sec_height = 0.041339

# Third rectangle (on top of second, two instances)
third_length = 0.059055
third_width = 0.11811
third_height = 0.088583
# Distances from end and side of second rectangle
third_from_end = 0.390573
third_from_side = 0.314204

# Start building
# 1. Base
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# 2. Cut out central hollow
hollow = cq.Workplane("XY").box(hollow_length, hollow_width, hollow_depth)
# Move hollow so bottom aligns with base bottom, and is centered in XY
hollow = hollow.translate((0, 0, (hollow_depth - base_height)/2))
base = base.cut(hollow)

# 3. Add second rectangle (on top of base, centered)
sec_z = (base_height + sec_height)/2  # bottom flush with base top
second_rect = cq.Workplane("XY").box(sec_length, sec_width, sec_height)
second_rect = second_rect.translate((0, 0, base_height/2 + sec_height/2))
assembly = base.union(second_rect)

# 4. Third rectangle - position relative to second rectangle's center
# The origin is at the center of the second rectangle, which is centered on the base
third_z = base_height + sec_height + third_height/2  # Sits on top of second rectangle
third_x = -(sec_length/2) + third_from_end + third_length/2
third_y = -(sec_width/2) + third_from_side + third_width/2
third_rect = cq.Workplane("XY").box(third_length, third_width, third_height)
third_rect = third_rect.translate((third_x, third_y, base_height + sec_height + third_height/2))

# 5. Mirror third rectangle across Y axis (opposite side)
third_rect_mirrored = cq.Workplane("XY").box(third_length, third_width, third_height)
third_rect_mirrored = third_rect_mirrored.translate((third_x, -third_y, base_height + sec_height + third_height/2))

# Combine all parts
assembly = assembly.union(third_rect).union(third_rect_mirrored)

# 6. Translate assembly so base is centered vertically at its half height
# Current Z origin is at base center, so no translation needed
# But if origin is at bottom, translate by base_height/2
# We'll assume bottom is at Z=0, so translate up by base_height/2
assembly = assembly.translate((0, 0, base_height/2))

# Export
assembly.val().exportStl("ToT.stl")