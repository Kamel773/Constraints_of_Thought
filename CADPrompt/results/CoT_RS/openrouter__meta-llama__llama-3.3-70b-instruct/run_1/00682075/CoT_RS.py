from cadquery import cq

def create_pedestal():
    # Create a new CadQuery assembly
    s = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.25)
    s2 = cq.Workplane("XY").rect(0.5, 0.5).extrude(0.25)
    s3 = cq.Workplane("XY").rect(0.25, 0.5).extrude(0.25)
    # Position the rectangles to form a three-step pedestal
    s2 = s2.translate((0, 0, 0.25))
    s3 = s3.translate((0, 0, 0.5))
    # Combine the three steps into a single shape
    pedestal = s.union(s2).union(s3)
    # Translate the pedestal to the desired position
    pedestal = pedestal.translate((0.375, -0.25, -0.020659))
    return pedestal

def main():
    pedestal = create_pedestal()
    # Export the 3D model as an STL file
    pedestal.val().exportStl("CoT_RS.stl")

if __name__ == "__main__":
    main()