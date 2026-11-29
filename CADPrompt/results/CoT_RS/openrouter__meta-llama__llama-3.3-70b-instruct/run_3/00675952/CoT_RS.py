from cadquery import cq


def create_trapezoidal_prism():
    # Create a new CadQuery assembly
    trap = (cq.Workplane("XY")
              .rect(1.49593, 0.382114, centered=True)
              .translate((0.026423, 0))
              .wedge(0.910569, 1.49593, 0.589754, -0.747582,0.747582, 0.589754, 1)
               )
    return trap


def main():
    trap = create_trapezoidal_prism()
    trap.val().exportStl("CoT_RS.stl")

if __name__ == '__main__':
    main()