import cadquery as cq

# Dimensions
main_length = 0.75
main_width = 0.75
main_height = 0.00195

ext_length = 0.281257
ext_width = 0.0625

# Create the main rectangle (box)
main_box = cq.Workplane("XY").box(main_length, main_width, main_height)

# Calculate the placement for the extension rectangle
# Right edge x = main_length / 2
# Halfway up the main box in Y: center of extension at y = 0.0
# Place bottom of extension at y = 0, but we want center at y = 0
# So center the extension at y = 0
# Z is the same (bottom face aligns)
ext_x = main_length / 2 + ext_length / 2
ext_y = 0.0
ext_z = 0.0  # same base plane as main

# Create the extension box and union it
ext_box = cq.Workplane("XY").transformed(offset=(ext_x, ext_y, 0)).box(ext_length, ext_width, main_height)

# Combine both solids
result = main_box.union(ext_box)

# Export to STL
result.val().exportStl("CoT_RS.stl")
