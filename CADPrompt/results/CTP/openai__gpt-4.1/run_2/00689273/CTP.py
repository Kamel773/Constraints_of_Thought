import cadquery as cq

cyl_d = 0.651607
cyl_r = cyl_d / 2
cyl_w = 0.325804
rect_w = 0.201998
rect_h = 0.065161
rect_l = 0.839006
rect_vertical_offset = 0.01

# Create cylinder
cyl = cq.Workplane('XY').circle(cyl_r).extrude(cyl_w, both=True)

# Calculate rectangle Z offset
rect_z = cyl_w / 2 + rect_vertical_offset + rect_h / 2

# Create box (without 'center' argument - not supported)
# By default, box() is centered at the origin if called from a centered Workplane
rect = (
    cq.Workplane('XY')
    .center(0, 0)
    .transformed(offset=(0, 0, rect_z))
    .box(rect_w, rect_l, rect_h)  # Removed center argument
)

# Union the two solids
result = cyl.union(rect)

# Export result to STL
result.val().exportStl('CTP.stl')