import cadquery as cq

# Dimensions
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.0018  # Reduced fillet radius to avoid geometry errors

# Step 1: Create the rectangular solid block
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Step 2: Apply fillet to the two edges along the length (longest edges on the side faces)
# These edges are parallel to the X axis (length direction)
# Make sure radius is less than half the minimum of width or height
safe_fillet = min(fillet_radius, width/2, height/2, length/2) - 1e-6  # ensure it's safe
if safe_fillet > 0:
    result = (
        result.edges("|X")
        .fillet(safe_fillet)
    )
else:
    print("Fillet radius too large, skipping fillet.")

# Export the result as STL
result.val().exportStl("Const.stl")