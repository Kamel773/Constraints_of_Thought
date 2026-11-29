import cadquery as cq

# Dimensions
dim_length = 0.051687    # Long rectangle length
rect_width = 0.120604    # Rectangle width
trapezium_base = dim_length  # Trapezium base matches shorter edge
trap_top = 0.025         # Arbitrary top length for isosceles trapezium (must be < base)
trap_height = 0.025      # Arbitrary height of trapezium
extrude_height = 0.75

# Start a new workplane
wp = cq.Workplane("XY")

# Draw rectangle (centered at origin for easier construction)
rect = wp.rect(dim_length, rect_width)

# Find the bottom edge (shorter edge) center to attach the trapezium
# Rectangle corners (centered):
# (-dim_length/2, -rect_width/2), (dim_length/2, -rect_width/2), (dim_length/2, rect_width/2), (-dim_length/2, rect_width/2)
# We'll attach the trapezium to the bottom edge: y = -rect_width/2

# Define the base center of the trapezium
trap_base_y = -rect_width/2

# Trapezium points:
# Base: from (-dim_length/2, trap_base_y) to (dim_length/2, trap_base_y)
# Top:  (
#   left: -trap_top/2, y = trap_base_y - trap_height
#   right: +trap_top/2, y = trap_base_y - trap_height
# )
trapezium_pts = [
    (-dim_length/2, trap_base_y),
    (dim_length/2, trap_base_y),
    (trap_top/2, trap_base_y - trap_height),
    (-trap_top/2, trap_base_y - trap_height)
]

# Create the combined 2D profile
profile = (
    wp.polyline([
        (-dim_length/2, rect_width/2),    # Top left
        (dim_length/2, rect_width/2),     # Top right
        (dim_length/2, trap_base_y),      # Bottom right (rectangle)
        (trap_top/2, trap_base_y - trap_height),  # Top right (trapezium)
        (-trap_top/2, trap_base_y - trap_height), # Top left (trapezium)
        (-dim_length/2, trap_base_y),            # Bottom left (rectangle)
        (-dim_length/2, rect_width/2)            # Closing to top left
    ]).close()
)

# Extrude
solid = profile.extrude(extrude_height)

# Export
solid.val().exportStl("CoT_RS.stl")
