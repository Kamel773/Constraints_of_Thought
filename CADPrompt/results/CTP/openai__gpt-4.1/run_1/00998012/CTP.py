import cadquery as cq

# Parameters
def make_ctp():
    base_length = 0.9375
    base_width = 1.5
    base_height = 0.375
    l_arm_short_length = 0.234375
    l_arm_height = 0.328125
    l_arm_long_length = base_length
    l_extrude_height = l_arm_height

    # Base block
    base_block = (
        cq.Workplane('XY')
        .box(base_length, base_width, base_height, centered=(True, True, False))
    )

    # L-arm sketch (on the top face of the base block)
    l_shape_wplane = base_block.faces('>Z').workplane()
    l_shape = (
        l_shape_wplane
        # Short arm rectangle
        .center(-base_length/2 + l_arm_short_length/2, base_width/2 - l_arm_height/2)
        .rect(l_arm_short_length, l_arm_height)
        # Long arm rectangle
        .center(base_length/2 - l_arm_short_length/2, 0)
        .rect(l_arm_long_length, l_arm_height)
        .combine()
        .extrude(l_extrude_height)
    )

    result = base_block.union(l_shape).translate((0,0,base_height/2))
    result.val().exportStl('CTP.stl')

make_ctp()