import cadquery as cq

# Parameters
bulb_diameter = 0.358436  # Circle diameter
stem_width = 0.592709     # Rectangle width (horizontal)
stem_length = 0.192347    # Rectangle length (not used, kept for reference)
stem_height = stem_width * 7  # Rectangle height (vertical)
stem_overlap = 0.02193    # Overlap of bottom of rectangle with circle
hole_diameter = 0.052367  # Hole diameter
hole_offset_from_top = 0.048552  # Offset from top edge of rectangle
depth = 0.029536          # Extrude depth

# Calculate rectangle center position
rect_center_y = (bulb_diameter/2) - stem_overlap + (stem_height/2)
rect_center_x = 0

# Calculate hole center
hole_center_x = 0
hole_center_y = rect_center_y + (stem_height/2) - hole_offset_from_top

# Create the 2D profile by combining circle & rectangle (union), then extrude, then cut the hole
# FIX: Use .add in a single Workplane to have a valid object stack for union
profile = (
    cq.Workplane("XY")
    .circle(bulb_diameter / 2)
    .add(
        cq.Workplane("XY").center(rect_center_x, rect_center_y).rect(stem_width, stem_height)
    )
)

# Extrude to create 3D object
solid = profile.extrude(depth)

# Cut the hole through the stem
result = solid.cut(
    cq.Workplane("XY").center(hole_center_x, hole_center_y).circle(hole_diameter / 2).extrude(depth + 1e-3)
)

# Export as STL
result.val().exportStl("Const.stl")