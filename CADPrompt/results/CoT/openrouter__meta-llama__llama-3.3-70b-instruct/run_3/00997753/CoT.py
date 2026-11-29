from cadquery import cq

def create_baking_mold():
    # Create a sketch of a square with rounded corners
    outer_square = (cq.Sketch()
                   .rect(1.5, 1.5)
                   .fillet(0.157235)
                   )
    # Extrude the sketch to a height of 0.655147 units
    outer_extrude = cq.Workplane("XY").placeSketch(outer_square).extrude(0.655147)
    # Create a sketch of an inner square with rounded corners
    inner_square = (cq.Sketch()
                  .rect(1.44759, 1.44759)
                  .fillet(0.13103)
                   )
    # Create the inner square on the top surface of the extruded object
    inner_extrude = (outer_extrude
                   .faces(">Z")
                   .workplane()
                   .placeSketch(inner_square)
                   .cutBlind(-0.655147)
                    )
    # Translate the object vertically by half the height of the extrusion
    mold = inner_extrude.translate((0, 0, 0.655147 / 2))
    return mold

def main():
    mold = create_baking_mold()
    mold.val().exportStl("CoT.stl")

if __name__ == "__main__":
    main()