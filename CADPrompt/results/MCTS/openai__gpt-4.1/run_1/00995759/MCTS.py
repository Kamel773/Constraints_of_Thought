import cadquery as cq

# Dimensions
length = 0.75        # X
width = 0.5          # Y
height = 0.375       # Z
semi_diameter = 0.5357
semi_radius = semi_diameter / 2

# Create base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Select the face at Y = -width/2
# For correct face selection and workplane placement, remove invalid centerOption argument
result = (
    result.faces("<Y")                # Select the face at Y = -width/2
          .workplane()                 # Start new workplane (default center)
          .moveTo(0, semi_radius)      # Start at bottom center of semicircle
          .threePointArc((semi_radius, 0), (0, -semi_radius))  # Draw semicircle
          .close()                     # Close the profile
          .cutBlind(-semi_radius)      # Cut into the block
)

# Export STL
result.val().exportStl("MCTS.stl")