import cadquery as cq

tabletop_length = 1.20302
tabletop_width = 0.55872
tabletop_height = 0.020134
leg_length = 0.060403
leg_width = 0.060403
leg_height = 0.75

# Create the tabletop, centered on XY plane
tabletop = cq.Workplane('XY').box(tabletop_length, tabletop_width, tabletop_height)

# Calculate leg offsets
x_offset = (tabletop_length - leg_length) / 2
y_offset = (tabletop_width - leg_width) / 2

# Create four legs at the corners
def make_leg(xo, yo):
    return (
        cq.Workplane('XY')
        .center(xo, yo)
        .box(leg_length, leg_width, leg_height)
        .translate((0, 0, -leg_height/2 - tabletop_height/2))
    )

legs = [make_leg(xo, yo) for xo in [x_offset, -x_offset] for yo in [y_offset, -y_offset]]

# Combine tabletop and legs into a single compound
result = cq.Compound.makeCompound([
    tabletop.val(),
    *(leg.val() for leg in legs)
])

# Export to STL
# The error was result.val().exportStl(), but result is already a Compound, so we just use result.exportStl()
result.exportStl('CTP.stl')