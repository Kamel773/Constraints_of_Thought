import cadquery as cq

def create_shape():
    # Create a new workplane
    wp = cq.Workplane("XY")
    
    # Move to the starting point of the shape
    wp = wp.moveTo(0, 0)
    
    # Draw the shape using lines and splines
    wp = wp.lineTo(0.024896, 0)
    wp = wp.spline([(0.024896, 0), (0.024896, 0.376169), (0, 0.376169)])
    wp = wp.lineTo(0, 0.752339)
    wp = wp.close()
    
    # Extrude the shape to create a 3D object
    result = wp.extrude(0.018672)
    
    # Export the result as an STL file
    result.val().exportStl("CoV.stl")

# Call the function to create and export the shape
create_shape()