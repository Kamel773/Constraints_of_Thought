import cadquery as cq

# Dimensions
length = 0.058594  # X axis (longer edge)
width = 0.75      # Y axis
height = 0.216797 # Z axis

# Fillet radius calculation
fillet_radius = height - 0.1875

# Start a 2D workplane
wp = cq.Workplane("XY")

# Draw rectangle centered on origin
rect = wp.rect(length, width)

# Select the two vertices on y = -width/2 (bottom edge)
# Using a string selector for Y coordinate
rect_obj = rect.vertices("<Y==-{:.6f}>").format(width/2)
# However, format() must be used on the string, not on the result.
# Correct usage:
selector = "<Y==-{:.6f}>".format(width/2)
rect_obj = rect.vertices(selector)

# Apply fillet to these two vertices
rect_obj = rect_obj.fillet(fillet_radius)

# Extrude the 2D shape
result = rect_obj.extrude(height)

# Export to STL
result.val().exportStl("CoT_RS.stl")
