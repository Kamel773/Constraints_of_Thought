from cadquery import cq

# Create the main square
main_square = cq.Workplane("XY").rect(1.1056,1.22951).extrude(0.122951)

# Create the small rectangles
small_rect = cq.Workplane("XY").rect(1.76342, 0.368852).extrude(0.122951)

# Position the small rectangles on the left and right edges of the main square
left_rect = small_rect.center(-1.1056/2 + 1.76342/2, 0)
right_rect = small_rect.center(1.1056/2 - 1.76342/2, 0)

# Combine the main square and the small rectangles
profile = main_square.union(left_rect.val()).union(right_rect.val())

# Save the 3D object as an STL file
profile.val().exportStl("CoT.stl")