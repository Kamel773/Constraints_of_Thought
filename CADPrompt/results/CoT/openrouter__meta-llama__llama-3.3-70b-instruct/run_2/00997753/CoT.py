from cadquery import cq

def create_baking_mold():
    # Create the initial square with rounded corners
    s = cq.Workplane("XY").rect(1.5, 1.5).fillet(0.157235)
    # Extrude the sketch to the specified height
    mold = s.extrude(0.655147)
    # Create the inner square with rounded corners
    inner_s = cq.Workplane("XY").rect(1.44759, 1.44759).fillet(0.13103)
    # Negatively extrude the inner square to create the hollow space
    hollow = inner_s.cutBlind(-0.655147)
    # Subtract the hollow space from the original mold
    mold = mold.cut(hollow)
    # Translate the mold vertically by half the height of the extrusion
    mold = mold.translate((0, 0, 0.655147 / 2))
    return mold

def main():
    mold = create_baking_mold()
    mold.val().exportStl("CoT.stl")

if __name__ == "__main__":
    main()