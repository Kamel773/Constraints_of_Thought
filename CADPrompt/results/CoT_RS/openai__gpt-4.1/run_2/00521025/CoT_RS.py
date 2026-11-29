import cadquery as cq

# Parameters
g_length = 1.0      # Prism length (X)
g_width = 0.1       # Prism width (Y)
g_height = 1.25     # Prism height (Z)
extrude_amount = 0.05  # Small extra extrusion

hole_length = 0.5   # Hole length (X)
hole_width = 0.1    # Hole width (Y), same as prism
hole_height = 0.075 # Hole height (Z)
hole_bottom_pad = 0.25 # Padding from base (Z)

# Create base prism
prism = (
    cq.Workplane("XY")
    .box(g_length, g_width, g_height)
    .faces("<Z").workplane()
    .rect(g_length, g_width)
    .extrude(extrude_amount)
)

# Calculate hole position: center in X/Y, in Z place at (hole_bottom_pad + hole_height/2)
hole_center_z = -g_height/2 + hole_bottom_pad + hole_height/2
prism_with_hole = (
    prism.cut(
        cq.Workplane("XY")
        .center(0, 0)
        .transformed(offset=(0, 0, hole_center_z))
        .box(hole_length, hole_width, hole_height)
    )
)

# Translate the whole structure slightly upwards and to the side for visualization
translated = prism_with_hole.translate((0.5, 0, 0.7))

# Export to STL
translated.val().exportStl("CoT_RS.stl")
