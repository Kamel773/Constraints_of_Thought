import cadquery as cq

# Dimensions
length = 0.75  # total length (X)
width = 0.75   # total width (Y)
height = 0.1875  # extrusion height

# Size of the rectangle to cut out from one corner to make the 'L'
# We'll remove a square of size 'cut_size' from the lower right corner
cut_size = 0.375  # You can adjust this size to get the desired 'L' proportions

# Create the main rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Cut out a smaller rectangle from one corner to form the 'L' shape
# We'll position the cut so it removes the lower right corner when viewed from above
cut = (
    cq.Workplane("XY")
    .moveTo((length - cut_size)/2, -(width - cut_size)/2)
    .rect(cut_size, cut_size)
    .extrude(height)
)

result = result.cut(cut)

# Optional: Fillet the outer edges for rounded corners (uncomment if desired)
# result = result.edges("|Z").fillet(0.05)

# Export to STL
result.val().exportStl("MCTS.stl")