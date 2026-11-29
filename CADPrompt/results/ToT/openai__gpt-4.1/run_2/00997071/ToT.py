import cadquery as cq

# Dimensions
g_main = 0.636792  # length of main rectangle (x direction)
w_main = 0.56638   # width of main rectangle (y direction)
ext_height = 0.099057

# Tabs
extra = 0.113207
w_tab = 0.141509
l_tab = g_main + 2*extra  # length of tab rectangles

# Hole
d_hole = 0.318396
r_hole = d_hole / 2

# Start a workplane
result = (
    cq.Workplane("XY")
    # Main rectangle, centered at origin
    .rect(g_main, w_main)
    # Left tab: tab is centered on the left (negative X), along the y=0 axis
    .workplane(offset=0)
    .center(-g_main/2, 0)
    .rect(l_tab, w_tab)
    # Right tab: tab is centered on the right (positive X), along the y=0 axis
    .workplane(offset=0)
    .center(g_main/2, 0)
    .rect(l_tab, w_tab)
    # Combine all 3 rectangles
    .consolidateWires()
    # Extrude
    .extrude(ext_height)
    # Cut center hole
    .faces('>Z').workplane(centerOption='CenterOfMass')
    .hole(d_hole)
)

# Export as STL
result.val().exportStl("ToT.stl")