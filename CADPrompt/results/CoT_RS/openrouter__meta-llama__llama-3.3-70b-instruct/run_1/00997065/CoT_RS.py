from cadquery import cq

# Create the top profile of the object
profile = (cq.Workplane('XY')
              .rect(1.1056, 1.22951)  # Create the main square
              .edges('<<')  # Select the left edge
              .fillet(0.1)  # Fillet the edge to make it smooth
              .workplane(offset=-0.5*1.22951)  # Move to the left edge centerline
              .rect(1.76342, 0.368852)  # Create the left rectangle
              .workplane(offset=1.22951)  # Move to the right edge centerline
              .rect(1.76342, 0.368852)  # Create the right rectangle
              )

# Extrude the profile to create the 3D object
obj = profile.extrude(finalDepth=0.122951)

# Save the object to an STL file
obj.val().exportStl("CoT_RS.stl")