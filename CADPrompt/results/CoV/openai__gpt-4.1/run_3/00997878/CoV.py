import cadquery as cq

# Parameters
def build():
    length = 0.448905
    width = 0.75
    height = 0.136861
    hole_length = 0.328467
    hole_width = 0.229927
    hole_spacing = 0.104015
    fillet_radius = 0.02

    # Main block
    block = cq.Workplane('XY').rect(length, width).extrude(height)

    # Holes (rectangular cutouts with filleted vertices)
    x_offset = (hole_length / 2) + (hole_spacing / 2)
    hole_profiles = (cq.Workplane('XY')
        .pushPoints([(-x_offset, 0), (x_offset, 0)])
        .rect(hole_length, hole_width)
        .extrude(height + 0.01)
        .faces('>Z').edges().fillet(fillet_radius)
    )

    # Cut holes out of the block
    result = block.cut(hole_profiles)
    # Export to STL
    result.val().exportStl('CoV.stl')

build()