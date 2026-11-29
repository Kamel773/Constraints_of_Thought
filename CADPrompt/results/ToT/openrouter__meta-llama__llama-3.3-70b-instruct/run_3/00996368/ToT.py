from cadquery import cq

def create_complex_object():
    # Create a sketch of a rectangle
    rect = cq.Workplane("XY").rect(0.399631, 0.091591)

    # Create a semi-hexagonal section
    hex_sec = (
        cq.Workplane("XY")
        .moveTo(0, 0)
        .lineTo(0.188808, 0)
        .lineTo(0.188808, 0.091591)
        .lineTo(0, 0.091591)
        .lineTo(0, 0)
        .close()
        .extrude(0.133054)
    )

    # Attach the semi-hexagonal section to the rectangle
    assembly = (
        rect
        .union(
            hex_sec.translate((0, 0, 0))
        )
        .extrude(0.133054)
    )

    # Trim the semi-hexagonal section to 2/3rd of the rectangle's length
    trimmed_assembly = (
        assembly
        .faces("<Z")
        .fillet(0.01)
        .faces(">Y")
        .workplane()
        .split(
            cq.Workplane("XY").rect(0.399631 * (2/3), 0.091591).translate((0.399631 * (1/3), 0, 0))
        )
    )

    return trimmed_assembly.val().exportStl("ToT.stl")

create_complex_object()