from cadquery import cq


def create_baking_mold():
    # Create a sketch of a square with rounded corners
    outer_square = (cq.Sketch()
                    .rect(1.5, 1.5)
                    .fillet(0.157235)
                    )

    # Extrude the sketch to a height of 0.655147 units
    outer_extrude = outer_square.extrude(0.655147)

    # Create another sketch of a square with rounded corners on the top surface
    inner_square = (cq.Sketch()
                    .rect(1.44759, 1.44759)
                    .fillet(0.13103)
                    )

    # Negatively extrude the inner square by 0.655147 units
    inner_cut = inner_square.extrude(-0.655147)

    # Cut the inner square from the outer extruded object
    mold = outer_extrude.cut(inner_cut.locate(cq.Location(cq.Vector(0, 0, 0.655147))))

    # Translate the object vertically by half the height of the extrusion
    final_mold = mold

    return final_mold

# Save the output as an STL file
result = create_baking_mold()
result.val().exportStl("CoT_RS.stl")