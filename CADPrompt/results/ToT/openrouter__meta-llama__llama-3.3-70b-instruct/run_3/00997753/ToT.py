from cadquery import cq

def create_baking_mold():
    # Create a sketch of a square with rounded corners
    mold = (cq.Workplane("XY")
              .rect(1.5, 1.5)
              .fillet(0.157235)
              .extrude(0.655147)
               # Sketch another square on the top surface
              .faces(">Z")
              .workplane(centerOption="CenterOfMass")
              .rect(1.44759, 1.44759)
              .fillet(0.13103)
               # Negatively extrude the inner square
              .cutThruAll()
               # Translate the object vertically
              .translate((0, 0, -0.655147/2)))
    return mold


def main():
    mold = create_baking_mold()
    mold.val().exportStl("ToT.stl")

if __name__ == "__main__":
    main()