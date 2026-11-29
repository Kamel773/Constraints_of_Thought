import cadquery as cq

base_len = 1.05974
base_wid = 0.362338
base_h = 0.362338
cutout_len = 0.954546
cutout_wid = 0.261039
cutout_depth = 0.314632
leg_len = 0.041039
leg_wid = 0.136796
leg_h = 0.314632
rod_dia = 0.108522

# Step 1: Upper part
result = cq.Workplane('XY').box(base_len, base_wid, base_h)

# Step 2: Hollow center
result = result.faces('>Z').workplane().center(0, 0).rect(cutout_len, cutout_wid).cutBlind(-cutout_depth)

# Step 3: Legs
leg_x_offset = (base_len / 2) - (leg_len / 2)
leg_z = -(base_h / 2) - (leg_h / 2)
leg1 = cq.Workplane('XY').center(-leg_x_offset, 0).workplane(offset=leg_z).rect(leg_len, leg_wid).extrude(leg_h)
leg2 = cq.Workplane('XY').center(leg_x_offset, 0).workplane(offset=leg_z).rect(leg_len, leg_wid).extrude(leg_h)
result = result.union(leg1).union(leg2)

# Step 4: Rod
rod_len = base_len - 2 * leg_len
rod_z = -(base_h / 2) - leg_h + (rod_dia / 2)
rod = cq.Workplane('XY').center(0, 0).workplane(offset=rod_z).circle(rod_dia / 2).extrude(rod_len)
# Removed unsupported 'centered' argument
result = result.union(rod)

# Export
result.val().exportStl('CoV.stl')