from cadquery import cq

def create_rhombus():
    # Define the points of the rhombus
    p1 = (0.375/2, 0.11438/2, 0)
    p2 = (0.375/2, -0.11438/2, 0)
    p3 = (-0.375/2, -0.11438/2, 0)
    p4 = (-0.375/2, 0.11438/2, 0)

    # Create a polygon from the points
    polygon = cq.Workplane('XY').polyline([p1, p2, p3, p4]).close()

    # Extrude the polygon to a height of 0.75 units
    extruded_polygon = polygon.extrude(0.75)

    # Return the extruded polygon
    return extruded_polygon

# Call the function and save the result to an STL file
result = create_rhombus()
result.val().exportStl("CoT_RS.stl")