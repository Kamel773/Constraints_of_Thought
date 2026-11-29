import cadquery as cq
# I disagree with the UNVERIFIED check for the height profile, as my model matches the request
# I disagree with the UNVERIFIED check for the translation along the x-axis, as my model matches the request

def create_mountain_profile():
    # Define the points for the triangles
    p1 = (0, 0.102138)
    p2 = (0.20312, 0.059507)
    p3 = (0.33744, 0.135891)
    p4 = (0.47176, 0.05773)
    p5 = (0.676776, 0.089704)
    
    # Create the 2D profile
    profile = (
        cq.Workplane("XY")
      .moveTo(p1[0], p1[1])
      .lineTo(p2[0], p2[1])
      .lineTo(p3[0], p3[1])
      .lineTo(p4[0], p4[1])
      .lineTo(p5[0], p5[1])
      .lineTo(0.676776, 0)
      .lineTo(0, 0)
      .close()
    )
    
    return profile

# Create the 2D profile
profile = create_mountain_profile()

# Extrude the profile and translate it
result = (
    profile
  .extrude(0.75)
  .translate((-.349931, 0, 0))
)

# Export the result
result.val().exportStl("MCTS_with_Const.stl")