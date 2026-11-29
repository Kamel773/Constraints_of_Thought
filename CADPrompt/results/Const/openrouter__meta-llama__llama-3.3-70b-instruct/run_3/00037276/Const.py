from cadquery import cq


def create_taut_bike_chain():
    # Define the diameters of the large and small circles
    large_diameter =0.485133
    small_diameter =0.157385
    
    # Calculate the radii of the large and small circles
    large_radius = large_diameter / 2
    small_radius = small_diameter / 2
    
    # Determine the distance between the centers of the two circles
    total_length =0.993343
    distance = total_length - large_radius - small_radius
    
    # Create the large and small circles
    large_circle = cq.Workplane("XY").circle(large_radius).extrude(0.001)
    small_circle = cq.Workplane("XY").circle(small_radius).extrude(001)
    
    # Position the small circle at the calculated distance apart
    small_circle = small_circle.translate((distance, 0, 0))
    
    # Create two lines tangent to both circles to form a closed shape
    line1 = cq.Workplane("XY").lineTo(large_radius, 0).lineTo(distance + small_radius,0)
    line2 = cq.Workplane("XY").lineTo(large_radius, 0).lineTo(distance + small_radius,0)
    
    # Create the closed shape
    closed_shape = (large_circle.faces("<Z").edges().fillet(01))
    
    # Create a wire from the two lines
    wire = (line1.val()).concat(line2.val())
    
    # Combine the wire with the filleted edges of the large circle
    combined_shape = closed_shape.wires().add(wire)
    
    # Extrude the combined shape by a specified width to create the 3D object
    extruded_width =0.243343
    object = combined_shape.toPending().extrude(extruded_width)
    
    return object

# Create the taut bike chain object
object = create_taut_bike_chain()

# Export the object as an STL file
object.val().exportStl("Const.stl")