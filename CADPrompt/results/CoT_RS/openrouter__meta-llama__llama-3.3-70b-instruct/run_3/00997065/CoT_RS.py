from cadquery import cq

# Create the top profile of the object
profile = (cq.Workplane('XY')
             .rect(1.1056, 1.22951)
             .edges('>>').fillet(0.1)
             .edges('<<').fillet(0.1)
             )

# Add two small rectangles to the left and right edges of the square
rect1 = (cq.Workplane('XY')
          .rect(1.76342, 0.368852)
          .translate((-(1.1056/2) - (1.76342/2), 0))
          )

rect2 = (cq.Workplane('XY')
          .rect(1.76342, 0.368852)
          .translate(((1.1056/2) + (1.76342/2), 0))
          )

# Combine the square and rectangles into a single profile
combined_profile = profile.union(rect1).union(rect2)

# Extrude the combined profile to a depth of 0.122951 units
result = combined_profile.extrude(0.122951)

# Save the result as an STL file
result.val().exportStl('CoT_RS.stl')