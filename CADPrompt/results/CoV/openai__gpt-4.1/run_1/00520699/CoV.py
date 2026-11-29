import cadquery as cq

bulb_dia = 0.15
bulb_height = 0.0375
stem_len = 0.691425
stem_wid = 0.093715
stem_height = 0.02625

# Create the bulb
bulb = cq.Workplane('XY').circle(bulb_dia / 2).extrude(bulb_height)

# Calculate the stem x offset
stem_x_offset = bulb_dia / 2 + stem_len / 2

# Create the stem (removed the 'center' argument, defaults to centered on XY, base at Z=0)
stem = (
    cq.Workplane('XY')
    .transformed(offset=(stem_x_offset, 0, bulb_height))
    .box(stem_len, stem_wid, stem_height)
)

# Union bulb and stem
result = bulb.union(stem)

# Export to STL
result.val().exportStl('CoV.stl')