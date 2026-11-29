from cadquery import cq

def create_wrench():
    # Create a sketch of a long rectangle
    rect = cq.Workplane("XY").rect(0.848067, 0.197368)
    # Replace the ends of the rectangle with two circles
    sketch = (cq.Workplane("XY")
               .moveTo(0.848067/2, 0.197368/2)
               .circle(0.157782/2)
               .moveTo(-0.848067/2, 0.197368/2)
               .circle(0.196626/2)
               .moveTo(-0.848067/2, -0.197368/2)
               .lineTo(0.848067/2, -0.197368/2)
               .lineTo(0.848067/2, 0.197368/2)
               .close()
              )
    # Extrude the sketch to form the basic shape of the wrench
    wrench = sketch.extrude(0.1)
    # Create two circular holes within the two circular ends of the wrench
    hole1 = (cq.Workplane("XY")
             .moveTo(0, 0)
             .circle(0.094737/2)
             .extrude(-0.1, combine=False)
            )
    hole2 = (cq.Workplane("XY")
             .moveTo(-0.848067, 0)
             .circle(0.094737/2)
             .extrude(-0.1, combine=False)
            )
    # Cut out the holes from the wrench
    wrench = wrench.cut(hole1)
    wrench = wrench.cut(hole2)
    return wrench

def main():
    wrench = create_wrench()
    ToT = wrench.val()
    ToT.exportStl("ToT.stl")

if __name__ == "__main__":
    main()