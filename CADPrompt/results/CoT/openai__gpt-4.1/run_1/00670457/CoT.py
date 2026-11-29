import cadquery as cq

# Rectangle dimensions
length = 0.051687  # long side
default_width = 0.120604  # short side (for the rectangle, but as per description, seems width > length)

# Trapezium dimensions
base = length  # base of trapezium attached to short edge of rectangle
trapezium_top = 0.025  # arbitrary shorter top (you can adjust as needed)
trapezium_height = 0.03  # arbitrary height of trapezium (adjust as needed)

# Calculate rectangle's top edge Y coordinate to attach trapezium
rect_top_y = length / 2

# Trapezium base is placed at the top edge of the rectangle
# Trapezium centered horizontally with base aligned to rectangle
trapezium_base_y = rect_top_y
trapezium_top_y = rect_top_y + trapezium_height

trapezium_points = [
    ( -base / 2, trapezium_base_y),
    (  base / 2, trapezium_base_y),
    (  trapezium_top / 2, trapezium_top_y),
    ( -trapezium_top / 2, trapezium_top_y),
]

# Begin sketch profile
wp = cq.Workplane("XY")

# Create the rectangle wire
wp = wp.moveTo(-default_width/2, -length/2)
wp = wp.lineTo(default_width/2, -length/2)
wp = wp.lineTo(default_width/2, length/2)
wp = wp.lineTo(-default_width/2, length/2)
wp = wp.close()

# Draw the trapezium wire (polygon)
wp = wp.moveTo(trapezium_points[0][0], trapezium_points[0][1])
for pt in trapezium_points[1:]:
    wp = wp.lineTo(pt[0], pt[1])
wp = wp.close()

# Extrude the profile
result = wp.extrude(0.75)

# Export to STL
result.val().exportStl("CoT.stl")
