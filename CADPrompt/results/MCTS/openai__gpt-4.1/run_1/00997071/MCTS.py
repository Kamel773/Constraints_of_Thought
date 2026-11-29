import cadquery as cq

# Dimensions
main_length = 0.636792
main_width = 0.56638
extrude_height = 0.099057

# Tab rectangle (smaller rectangles) dimensions
# Each tab is as long as (main_length + 2*0.113207) = 0.636792 + 0.226414 = 0.863206
# Each tab is 0.141509 wide
# The tab is centered on the long edge, so it extends beyond the main rectangle on both sides

tab_length = 0.863206
tab_width = 0.141509

# Hole dimensions
hole_diameter = 0.318396

# Start new workplane
result = (
    cq.Workplane("XY")
    # Draw main rectangle centered at origin
    .rect(main_length, main_width)
    # Draw bottom tab (centered on Y = -main_width/2)
    .rect(tab_length, tab_width, centered=(True, True)).translate((0, -(main_width/2), 0))
    # Draw top tab (centered on Y = +main_width/2)
    .rect(tab_length, tab_width, centered=(True, True)).translate((0, (main_width/2), 0))
    # Combine all profiles
    .combine() # Ensures all these sketches are one profile
    # Extrude to required height
    .extrude(extrude_height)
    # Cut the circular hole through the center
    .faces('>Z').workplane(centerOption='CenterOfMass')
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("MCTS.stl")