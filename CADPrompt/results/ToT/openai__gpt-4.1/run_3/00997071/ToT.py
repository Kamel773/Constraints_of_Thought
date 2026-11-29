import cadquery as cq

# Main rectangle dimensions
main_length = 0.636792
main_width = 0.56638
main_height = 0.099057

# Tab rectangle dimensions
extra = 0.113207

tab_length = main_length + 2 * extra  # 0.636792 + 0.113207*2
# = 0.863206

tab_width = 0.141509

tab_offset = (main_width / 2) + (tab_width / 2)  # Offset from center

# Circle (hole) parameters
hole_diameter = 0.318396

# Start sketching
result = (
    cq.Workplane("XY")
    # Main rectangle
    .rect(main_length, main_width)
    # Add tab at top
    .pushPoints([(0, tab_offset)])
    .rect(tab_length, tab_width)
    # Add tab at bottom
    .pushPoints([(0, -tab_offset)])
    .rect(tab_length, tab_width)
    # Extrude shape
    .extrude(main_height)
    # Cut center hole
    .faces('>Z').workplane(centerOption='CenterOfBoundBox')
    .hole(hole_diameter)
)

# Export to STL
result.val().exportStl("ToT.stl")