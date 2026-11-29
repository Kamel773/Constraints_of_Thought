import cadquery as cq

# === Step 1: Define main rectangle ===
main_length = 0.636792
main_width = 0.56638

# === Step 2: Define tab dimensions ===
tab_extension = 0.113207
# Each tab is longer than the main rectangle by 2*tab_extension (one on each side)
tab_length = main_length + 2 * tab_extension  # 0.863206
# Tab width is the thickness of the tab (extends perpendicular to long edge)
tab_width = 0.141509

# === Step 3 & 4: Position tabs symmetrically on both long edges ===
# The main rectangle will be centered at (0,0)
# Tabs will be centered horizontally, flush with top and bottom edges.

# Calculate convenient references for centers/edges
offset_y = (main_width / 2) + (tab_width / 2)

# Start with an empty 2D workplane
wp = cq.Workplane("XY")

# Draw the main rectangle at the center
main_rect = wp.rect(main_length, main_width)

# Draw the first tab (top)
tab1 = (
    wp.rect(tab_length, tab_width)
      .translate((0, offset_y, 0))
)

# Draw the second tab (bottom)
tab2 = (
    wp.rect(tab_length, tab_width)
      .translate((0, -offset_y, 0))
)

# Union all shapes into a single outline
outline = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .rect(tab_length, tab_width).translate((0, offset_y, 0))
    .rect(tab_length, tab_width).translate((0, -offset_y, 0))
    .combine()  # Merge all faces into one
)

# === Step 6: Extrude combined outline ===
extrude_height = 0.099057
solid = outline.extrude(extrude_height)

# === Step 7: Cut center hole ===
hole_diameter = 0.318396
# The center is at (0, 0)
result = solid.faces('>Z').workplane(centerOption="CenterOfMass").hole(hole_diameter)

# Export as STL
result.val().exportStl("Const.stl")