from cadquery import cq


def create_trapezoidal_prisms():
    # Create the first trapezoidal prism
    trap1 = (cq.Workplane("XY")
             .rect(1.11043/2, 1.0011)
             .workplane(offset=0.625913)
             .rect(0.55953/2, 1.0011)
             .loft())
    # Create the second trapezoidal prism
    trap2 = (cq.Workplane("XY")
             .rect(1.27908/2, 0.201835)
             .workplane(offset=0.75)
             .rect(0.619642/2, 0.201835)
             .loft())
    # Attach the second trapezoid to one side of the first trapezoid
    result = trap1.union(trap2.translate((0.5*1.11043 - 0.5*1.27908,0, 0)).rotate(cq.Vector(0,0,1), 0.0))
    return result


def main():
    # Save the output as an STL file
    create_trapezoidal_prisms().val().exportStl("CoT_RS.stl")

if __name__ == "__main__":
    main()