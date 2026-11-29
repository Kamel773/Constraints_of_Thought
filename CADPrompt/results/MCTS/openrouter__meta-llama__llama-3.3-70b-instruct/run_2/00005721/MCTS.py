from cadquery import cq

def create_obtuse_scalene_triangle():
    # Define the dimensions of the triangle
    length = 1.5
    width = 0.73113
    depth = 0.00472

    # Sketch the obtuse scalene triangle on the X-Y plane, centered at the origin
    triangle = (cq.Workplane("XY")
                 .moveTo(-length/2, -width/2)
                 .lineTo(length/2, -width/2)
                 .lineTo(0, width/2)
                 .close()
                 )

    # Extrude the sketched triangle to a depth along the positive Z-axis to create the 3D model
    triangle = triangle.extrude(depth)

    # Orient the extruded triangle such that one of its angles faces upwards by rotating it around the Z-axis if necessary
    # Since the triangle is already centered and one angle is facing upwards, no rotation is needed

    return triangle

# Create the 3D model and export it as an STL file
result = create_obtuse_scalene_triangle().val()
result.exportStl("MCTS.stl")