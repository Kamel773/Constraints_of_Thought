import cadquery as cq

# Parameters
def main():
    base_length = 0.9375
    base_width = 1.5
    base_height = 0.375
    l_arm1_length = 0.234375
    l_arm1_height = 0.328125
    l_arm2_length = base_length
    l_extrude_height = base_height

    # Base block
    base = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)

    # Create L shape as two rectangles (as sketches), union wires before extrusion
    # First rectangle (vertical leg of L)
    l_sketch = (
        cq.Workplane('XY')
        .moveTo(base_length/2 - l_arm1_length/2, base_width/2 - l_arm1_height/2)
        .rect(l_arm1_length, l_arm1_height)
        .moveTo(base_length/2 - l_arm2_length/2, base_width/2 + l_arm1_height/2)
        .rect(l_arm2_length, l_arm1_height)
    )
    # This produces two wires on the same plane; extrude will produce the unioned solid L
    l_shape = l_sketch.extrude(l_extrude_height)

    # Position the L shape on top of the base
    l_on_base = l_shape.translate((0, 0, base_height))

    # Union L with base
    result = base.union(l_on_base)
    result = result.translate((0, 0, base_height/2))

    # Export STL
    result.val().exportStl('CTP.stl')

if __name__ == '__main__':
    main()