from cadquery import cq

def create_3d_object():
    # Create the side profile of the object
    profile = (cq.Sketch()
                .rect(0.75, 0.0018)
                .add(cq.Sketch().rect(0.021, 0.021).translate((0.375, 0.0018)).val())
                .add(cq.Sketch().rect(0.0192, 0.0192).translate((0.375, 0.0228)).val())
                )
    
    # Extrude the profile to create the 3D object
    obj = profile.extrude(0.84)
    
    # Save the object as an STL file
    obj.val().exportStl("CoT_RS.stl")
    
# Call the function to create the 3D object
create_3d_object()