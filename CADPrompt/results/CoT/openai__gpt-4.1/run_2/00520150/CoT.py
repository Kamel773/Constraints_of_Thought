import cadquery as cq

# Define the dimensions
length = 0.75      # Overall length (X)
width = 0.75       # Overall width (Y)
height = 0.1875    # Thickness to extrude (Z)
leg_thickness = 0.25  # Thickness of the 'L' legs

# Create the 'L' shape as a 2D profile
result = (
    cq.Workplane('XY')
    .rect(length, leg_thickness)  # Horizontal leg of 'L' (bottom)
    .rect(leg_thickness, width)   # Vertical leg of 'L' (left)
    .combine()  # Combine overlapping rectangles into a single profile (CQ >=2.1)
    .extrude(height)
)

# Export as STL
result.val().exportStl('CoT.stl')
