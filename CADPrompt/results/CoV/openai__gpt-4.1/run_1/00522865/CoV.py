import cadquery as cq
# Dimensions
base_len = 1.5
base_wid = 1.2
base_ht = 0.147638
pocket_len = 0.975
pocket_wid = 0.675
pocket_dep = 0.11811
sec_len = 1.25274
sec_wid = 0.982742
sec_ht = 0.041339
third_len = 0.059055
third_wid = 0.11811
third_ht = 0.088583
third_off_len = 0.390573
third_off_wid = 0.314204

# Create base
result = cq.Workplane('XY').box(base_len, base_wid, base_ht)

# Pocket in base (negative Z direction)
result = result.faces('>Z').workplane(centerOption='CenterOfMass').rect(pocket_len, pocket_wid).cutBlind(-pocket_dep)

# Second box sits on top of the base (combine=True merges solids)
result = result.faces('>Z').workplane(centerOption='CenterOfMass').box(sec_len, sec_wid, sec_ht, combine=True)

# Position for third rectangles (relative to second box)
base_z = base_ht / 2
sec_z = base_ht + sec_ht / 2
third_z = base_ht + sec_ht + third_ht / 2
third_x = -(sec_len / 2) + third_off_len + third_len / 2
third_y = -(sec_wid / 2) + third_off_wid + third_wid / 2

# First third rectangle
third_box1 = cq.Workplane('XY').transformed(offset=(third_x, third_y, third_z)).box(third_len, third_wid, third_ht)
result = result.union(third_box1)

# Mirrored third rectangle
mirror_x = (sec_len / 2) - third_off_len - third_len / 2
third_box2 = cq.Workplane('XY').transformed(offset=(mirror_x, third_y, third_z)).box(third_len, third_wid, third_ht)
result = result.union(third_box2)

# Center the object in Z so the base is at Z=0
result = result.translate((0, 0, -base_ht / 2))

# Export STL
result.val().exportStl('CoV.stl')