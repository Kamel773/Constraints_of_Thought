from cadquery import cq

def create_trapezoidal_prism():
    # Create a new CADQuery assembly
    trap = cq.Workplane("XY").rect(1.49593, 0.382114).extrude(0.589754)
    # Create the trapezoid shape
    trap = (cq.Workplane("XY")
           .moveTo(-1.49593/2 + 0.026423, 0.382114/2)
           .lineTo(-0.910569/2 + 0.026423, -0.382114/2)
           .lineTo(0.910569/2 + 0.026423, -0.382114/2)
           .lineTo(1.49593/2 + 0.026423, 0.382114/2)
           .close()
           .extrude(0.589754))
    return trap

def main():
    trap = create_trapezoidal_prism()
    trap.val().exportStl("ToT.stl")

if __name__ == '__main__':
    main()